from agents.travel_agents import run_agent, format_request


def supervisor_agent(state):
    request = state.get("request", {})
    context = format_request(request)

    instructions = """
You are the Chief Supervisor Agent of NORTHSTAR.

Your responsibilities:
1. Analyze the traveler's complete requirements.
2. Identify the most important planning priorities.
3. Delegate responsibilities to the five specialist agents.
4. Define coordination instructions for each agent.
5. Identify budget, duration and preference constraints.
6. Ensure the final result is consistent.

Your specialist agents are:
- Destination Intelligence Agent
- Accommodation Intelligence Agent
- Transportation Intelligence Agent
- Activities and Experiences Agent
- Chief Travel Synthesis Agent

Return a structured execution plan with:
A. Request analysis
B. Agent delegation
C. Execution priorities
D. Budget constraints
E. Quality-control instructions

Do not claim that any booking has been made.
"""

    plan = run_agent(
        "Chief Supervisor Agent",
        instructions,
        context,
    )

    updated_request = dict(request)
    updated_request["supervisor_execution_plan"] = plan

    return {
        "request": updated_request,
        "supervisor_result": plan,
    }
