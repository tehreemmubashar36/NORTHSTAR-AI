import asyncio
import uuid

import streamlit as st
from langgraph.types import Command

from graph.workflow import build_graph


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="NORTHSTAR | Multi-Agent Travel Planner",
    page_icon="âœˆï¸",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==================================================
# DESIGN SYSTEM
# ==================================================

st.markdown("""
<style>
.stApp {
    background-color: #090909;
    color: #E8E4DC;
}

[data-testid="stSidebar"] {
    background-color: #101010;
    border-right: 1px solid #92743B;
}

h1, h2, h3 {
    color: #C5A45B !important;
}

p, label, span {
    color: #D5D0C7;
}

.stButton > button {
    background-color: #92743B;
    color: white;
    border: 1px solid #C5A45B;
    border-radius: 7px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #C5A45B;
    color: black;
}

[data-testid="stMetric"] {
    background-color: #151515;
    border: 1px solid #92743B;
    padding: 15px;
    border-radius: 8px;
}

hr {
    border-color: #514126;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# TEXT NORMALIZATION
# ==================================================

def readable_text(value):
    """Convert LangChain content blocks into readable Markdown."""

    if isinstance(value, str):
        return value

    if isinstance(value, list):
        parts = []

        for item in value:
            if isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(str(item.get("text", "")))
            elif isinstance(item, str):
                parts.append(item)

        return "\n\n".join(part for part in parts if part)

    if isinstance(value, dict):
        if "text" in value:
            return str(value["text"])

    return str(value) if value is not None else ""


# ==================================================
# HEADER
# ==================================================

st.markdown(
    "<h1 style='text-align:center;'>âœˆï¸ NORTHSTAR</h1>",
    unsafe_allow_html=True,
)

st.markdown(
    "<p style='text-align:center; letter-spacing:3px;'>"
    "MULTI-AGENT INTELLIGENCE | POWERED BY LANGGRAPH"
    "</p>",
    unsafe_allow_html=True,
)

st.divider()

st.markdown("## Plan Your Journey")

st.write(
    "Submit your travel requirements. Our specialized AI agents "
    "will collaborate to create a personalized travel itinerary."
)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## NORTHSTAR")
    st.caption("Multi-Agent Travel Intelligence")
    st.divider()

    st.markdown("### System Architecture")

    st.success("Stage 1 â€” LangGraph Agents")
    st.success("Stage 2 â€” MCP Tool Integration")
    st.success("Stage 3 â€” Supervisor Agent")
    st.success("Stage 4 â€” Safety Guardrails")
    st.success("Stage 5 â€” Human-in-the-Loop")
    st.info("Stage 6 â€” Memory & Observability")

    st.divider()
    st.caption("Powered by Gemini + LangGraph + MCP")


# ==================================================
# LANGGRAPH WORKFLOW
# ==================================================

@st.cache_resource
def get_workflow():
    return build_graph()


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "pending_review": False,
    "review_thread_id": None,
    "review_original": "",
    "review_data": {},
    "completed_result": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# TRAVEL INPUT FORM
# ==================================================

with st.form("travel_planning_form"):

    st.markdown("### Travel Requirements")

    col1, col2 = st.columns(2)

    with col1:

        destination = st.text_input(
            "Destination",
            placeholder="e.g. Istanbul",
        )

        departure_city = st.text_input(
            "Departure City",
            placeholder="e.g. Islamabad",
        )

        days = st.number_input(
            "Trip Duration (Days)",
            min_value=1,
            max_value=90,
            value=5,
        )

    with col2:

        total_budget = st.number_input(
            "Total Travel Budget (USD)",
            min_value=1.0,
            value=1000.0,
            step=100.0,
        )

        travelers = st.number_input(
            "Number of Travelers",
            min_value=1,
            max_value=30,
            value=2,
        )

        travel_style = st.selectbox(
            "Travel Style",
            [
                "Cultural",
                "Adventure",
                "Luxury",
                "Budget",
                "Relaxation",
                "Business",
                "Family",
            ],
        )

    preferences = st.text_area(
        "Additional Preferences",
        placeholder="e.g. historical places, local food, museums, shopping...",
    )

    submitted = st.form_submit_button(
        "GENERATE TRAVEL PLAN",
        use_container_width=True,
    )


# ==================================================
# DISPLAY FINAL RESULTS
# ==================================================

def display_completed_result(result, request):

    if result.get("guardrail_status") == "blocked":

        st.error("Input Guardrail: Request blocked")

        st.warning(
            result.get(
                "guardrail_message",
                "Request failed validation.",
            )
        )

        return

    if result.get("approval_status") == "rejected":

        st.error("Human Review: Itinerary rejected.")

        st.warning(
            result.get(
                "approval_message",
                "Workflow stopped.",
            )
        )

        return

    if result.get("output_guardrail_status") == "warning":

        st.warning("Output Guardrail: Review the warnings below.")

        for warning in result.get("output_guardrail_warnings", []):
            st.write("- " + warning)

    else:

        st.success("Output Guardrail: Final report checks passed.")

    st.success("Travel planning workflow completed successfully!")

    # Supervisor

    with st.expander(
        "Chief Supervisor â€” Delegation & Execution Plan",
        expanded=True,
    ):

        st.markdown(
            readable_text(
                result.get(
                    "supervisor_result",
                    "No supervisor plan returned.",
                )
            )
        )

    # MCP

    st.divider()
    st.markdown("## MCP Intelligence")

    mcp_col1, mcp_col2, mcp_col3 = st.columns(3)

    with mcp_col1:
        st.metric("MCP Tools", "3")

    with mcp_col2:
        st.metric("Travelers", request["travelers"])

    with mcp_col3:
        st.metric(
            "Estimated Budget",
            f"${request['total_budget']:,.2f}",
        )

    with st.expander(
        "MCP Intelligence â€” Tool Results",
        expanded=True,
    ):

        st.subheader("Destination Guide")
        st.json(result.get("mcp_guide", {}))

        st.subheader("Budget Calculation")
        st.json(result.get("mcp_budget", {}))

        st.subheader("Packing Checklist")
        st.json(result.get("mcp_packing", {}))

    # Specialist agents

    st.divider()
    st.markdown("## Multi-Agent Travel Intelligence")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Final Itinerary",
        "Destination",
        "Accommodation",
        "Transportation",
        "Activities",
    ])

    with tab1:

        st.markdown("### Your Personalized Travel Plan")

        st.markdown(
            readable_text(
                result.get(
                    "final_itinerary",
                    "No final itinerary was returned.",
                )
            )
        )

    with tab2:

        st.markdown("### Destination Intelligence")

        st.markdown(
            readable_text(result.get("destination_result", "No result returned."))
        )

    with tab3:

        st.markdown("### Accommodation Recommendations")

        st.markdown(
            readable_text(result.get("accommodation_result", "No result returned."))
        )

    with tab4:

        st.markdown("### Transportation Planning")

        st.markdown(
            readable_text(result.get("transportation_result", "No result returned."))
        )

    with tab5:

        st.markdown("### Activities and Experiences")

        st.markdown(
            readable_text(result.get("activities_result", "No result returned."))
        )

    st.divider()

    st.caption(
        "NORTHSTAR | Stage 5 â€” Human-in-the-Loop Architecture"
    )


# ==================================================
# EXECUTE MULTI-AGENT WORKFLOW
# ==================================================

if submitted:

    if not destination.strip():

        st.error("Please enter a destination.")
        st.stop()

    daily_budget = total_budget / (days * travelers)

    request = {
        "destination": destination.strip(),
        "departure_city": departure_city.strip(),
        "days": int(days),
        "duration": int(days),
        "trip_duration": int(days),
        "budget": float(total_budget),
        "total_budget": float(total_budget),
        "daily_budget_per_person": float(daily_budget),
        "travelers": int(travelers),
        "travel_style": travel_style,
        "preferences": preferences.strip(),
    }

    st.session_state.pending_review = False
    st.session_state.completed_result = None
    st.session_state.review_data = {}

    thread_id = uuid.uuid4().hex

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    st.divider()
    st.markdown("## Intelligence Workflow")

    try:

        with st.spinner(
            "NORTHSTAR agents are collaborating on your travel plan..."
        ):

            graph = get_workflow()

            result = asyncio.run(
                graph.ainvoke(
                    {"request": request},
                    config=config,
                )
            )

        if result.get("guardrail_status") == "blocked":

            st.error("Input Guardrail: Request blocked")

            st.warning(
                result.get(
                    "guardrail_message",
                    "Request failed validation.",
                )
            )

        elif result.get("__interrupt__"):

            interrupt_data = result["__interrupt__"][0].value

            # Store the complete readable itinerary.

            original_itinerary = readable_text(
                interrupt_data.get("itinerary", "")
            )

            st.session_state.pending_review = True

            st.session_state.review_thread_id = thread_id

            st.session_state.review_original = original_itinerary

            st.session_state.review_data = {
                "request": request,
                "supervisor_result": result.get("supervisor_result", ""),
                "mcp_guide": result.get("mcp_guide", {}),
                "mcp_budget": result.get("mcp_budget", {}),
                "mcp_packing": result.get("mcp_packing", {}),
                "destination_result": result.get("destination_result", ""),
                "accommodation_result": result.get("accommodation_result", ""),
                "transportation_result": result.get("transportation_result", ""),
                "activities_result": result.get("activities_result", ""),
            }

            st.rerun()

        else:

            st.error("Workflow did not reach the human review checkpoint.")

            st.json(result)

    except Exception as error:

        st.error("The travel planning workflow encountered an error.")

        st.exception(error)


# ==================================================
# HUMAN-IN-THE-LOOP REVIEW SCREEN
# ==================================================

if st.session_state.pending_review:

    st.divider()

    st.markdown("## Human-in-the-Loop Review")

    st.success("AI itinerary generated. Human approval is required.")

    st.markdown(
        "Review the complete itinerary below. You can read it, "
        "edit it, and then approve or reject the proposed plan."
    )

    # FULL READABLE ITINERARY

    st.markdown("### Complete AI-Generated Travel Itinerary")

    st.markdown(
        st.session_state.review_original
    )

    st.divider()

    # EDITABLE ITINERARY

    st.markdown("### Edit the Travel Itinerary")

    edited_itinerary = st.text_area(
        "Modify the complete itinerary before approval:",
        value=st.session_state.review_original,
        height=600,
        key="human_review_editor",
    )

    st.caption(
        "Your changes will be submitted to LangGraph when you approve."
    )

    approve_col, reject_col = st.columns(2)

    with approve_col:

        approve = st.button(
            "APPROVE & FINALIZE",
            use_container_width=True,
        )

    with reject_col:

        reject = st.button(
            "REJECT ITINERARY",
            use_container_width=True,
        )

    if approve or reject:

        try:

            graph = get_workflow()

            config = {
                "configurable": {
                    "thread_id": st.session_state.review_thread_id
                }
            }

            if reject:

                decision = {
                    "action": "reject"
                }

            else:

                changed = (
                    edited_itinerary
                    != st.session_state.review_original
                )

                decision = {
                    "action": "edit" if changed else "approve",
                    "edited_itinerary": (
                        edited_itinerary if changed else None
                    ),
                }

            with st.spinner(
                "Resuming the LangGraph workflow..."
            ):

                final_result = asyncio.run(
                    graph.ainvoke(
                        Command(resume=decision),
                        config=config,
                    )
                )

            st.session_state.pending_review = False
            st.session_state.review_thread_id = None

            st.session_state.completed_result = {
                "result": final_result,
                "request": st.session_state.review_data["request"],
            }

            st.rerun()

        except Exception as error:

            st.error("Human review could not be processed.")

            st.exception(error)


# ==================================================
# FINAL APPROVED RESULTS
# ==================================================

if st.session_state.completed_result:

    completed = st.session_state.completed_result

    st.divider()

    st.markdown("## Final Travel Intelligence")

    display_completed_result(
        completed["result"],
        completed["request"],
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    "<p style='text-align:center; color:#92743B;'>"
    "NORTHSTAR | MULTI-AGENT INTELLIGENCE"
    "</p>",
    unsafe_allow_html=True,
)
