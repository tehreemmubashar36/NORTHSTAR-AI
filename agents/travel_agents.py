
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")


# --------------------------------------------------
# GEMINI MODEL
# --------------------------------------------------

def get_llm():
    """Initialize Gemini using the project's environment configuration."""

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY is missing from .env")

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
    )


# --------------------------------------------------
# REQUEST FORMATTER
# --------------------------------------------------

def format_request(request):
    """Convert structured travel requirements into readable text."""

    if isinstance(request, dict):
        return "\n".join(
            f"{key.replace('_', ' ').title()}: {value}"
            for key, value in request.items()
        )

    return str(request)


# --------------------------------------------------
# AGENT EXECUTION WITH RETRIES
# --------------------------------------------------

def run_agent(role, instructions, context):
    """Execute an AI agent with automatic retry support."""

    llm = get_llm()

    prompt = f"""
You are the {role} in NORTHSTAR,
a intelligent multi-agent travel planning system.

Your responsibilities:
{instructions}

TRAVEL REQUIREMENTS:
{context}

IMPORTANT RULES:
- Give practical and clearly organized recommendations.
- Never claim that flights, hotels, or activities are booked.
- Never invent confirmed prices or availability.
- Clearly label estimates and assumptions.
- Respect the traveler's budget and preferences.
- Coordinate your recommendations with the overall trip.

Provide a professional, useful response.
"""

    response = llm.with_retry(
        stop_after_attempt=3,
        wait_exponential_jitter=True,
    ).invoke(prompt)

    return response.content


# --------------------------------------------------
# DESTINATION AGENT
# --------------------------------------------------

def destination_agent(state):

    request = format_request(state.get("request", {}))
    guide = state.get("mcp_guide", "")

    context = f"""
{request}

MCP DESTINATION GUIDE:
{guide}
"""

    result = run_agent(
        "Destination Intelligence Agent",
        """
Analyze the requested destination.

Identify:
- Destination overview
- Important landmarks
- Culture and local customs
- Best areas to explore
- Practical travel considerations
""",
        context,
    )

    return {"destination_result": result}


# --------------------------------------------------
# ACCOMMODATION AGENT
# --------------------------------------------------

def accommodation_agent(state):

    request = format_request(state.get("request", {}))
    destination = state.get("destination_result", "")

    context = f"""
{request}

DESTINATION RESEARCH:
{destination}
"""

    result = run_agent(
        "Accommodation Intelligence Agent",
        """
Recommend suitable accommodation options and areas.

Consider:
- Budget suitability
- Location and accessibility
- Hotel categories
- Important amenities
- Advantages and disadvantages

Do not invent live hotel availability or confirmed prices.
""",
        context,
    )

    return {"accommodation_result": result}


# --------------------------------------------------
# TRANSPORTATION AGENT
# --------------------------------------------------

def transportation_agent(state):

    request = format_request(state.get("request", {}))
    destination = state.get("destination_result", "")

    context = f"""
{request}

DESTINATION RESEARCH:
{destination}
"""

    result = run_agent(
        "Transportation Intelligence Agent",
        """
Develop a transportation strategy.

Consider:
- Arrival and departure transportation
- Airport transfers
- Public transportation
- Local mobility
- Estimated transportation costs where appropriate
- Practical route-planning advice

Do not claim to have booked transportation.
""",
        context,
    )

    return {"transportation_result": result}


# --------------------------------------------------
# ACTIVITIES AGENT
# --------------------------------------------------

def activities_agent(state):

    request = format_request(state.get("request", {}))
    destination = state.get("destination_result", "")

    context = f"""
{request}

DESTINATION RESEARCH:
{destination}
"""

    result = run_agent(
        "Activities and Experiences Agent",
        """
Recommend meaningful activities and experiences.

Consider:
- Sightseeing
- Cultural experiences
- Food and restaurants
- Shopping
- Entertainment
- Daily activity suggestions

Adapt recommendations to the travel style and available trip duration.
""",
        context,
    )

    return {"activities_result": result}


# --------------------------------------------------
# SYNTHESIS AGENT
# --------------------------------------------------

def synthesis_agent(state):

    request = format_request(state.get("request", {}))

    context = f"""
TRAVEL REQUIREMENTS:
{request}

DESTINATION INTELLIGENCE:
{state.get("destination_result", "Not available")}

ACCOMMODATION RECOMMENDATIONS:
{state.get("accommodation_result", "Not available")}

TRANSPORTATION PLAN:
{state.get("transportation_result", "Not available")}

ACTIVITIES AND EXPERIENCES:
{state.get("activities_result", "Not available")}

MCP DESTINATION GUIDE:
{state.get("mcp_guide", "Not available")}

MCP BUDGET CALCULATION:
{state.get("mcp_budget", "Not available")}

MCP PACKING CHECKLIST:
{state.get("mcp_packing", "Not available")}
"""

    result = run_agent(
        "Chief Travel Synthesis Agent",
        """
Combine all specialist-agent findings into one comprehensive
personalized travel itinerary.

Structure the final output as:

1. Executive Travel Summary
2. Destination Overview
3. Day-by-Day Itinerary
4. Accommodation Strategy
5. Transportation Strategy
6. Activities and Experiences
7. Budget Breakdown
8. Packing Essentials
9. Important Travel Recommendations

Ensure the itinerary respects the supplied duration, traveler count,
budget, departure city and preferences.

Identify estimates clearly. Do not claim bookings or live availability.
""",
        context,
    )

    return {"final_itinerary": result}
