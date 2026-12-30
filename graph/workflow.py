from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from agents.guardrails import input_guardrail, output_guardrail
from agents.supervisor import supervisor_agent
from agents.human_review import human_review_node

from agents.travel_agents import (
    destination_agent,
    accommodation_agent,
    transportation_agent,
    activities_agent,
    synthesis_agent,
)

from agents.mcp_tools import run_travel_mcp_tools


class TravelState(TypedDict, total=False):
    request: dict

    guardrail_status: str
    guardrail_message: str
    output_guardrail_status: str
    output_guardrail_warnings: list

    supervisor_result: str

    mcp_guide: Any
    mcp_budget: Any
    mcp_packing: Any

    destination_result: str
    accommodation_result: str
    transportation_result: str
    activities_result: str
    final_itinerary: str

    approval_status: str
    approval_message: str


def route_after_input_guardrail(state):
    return (
        "supervisor"
        if state.get("guardrail_status") == "approved"
        else "end"
    )


def route_after_human_review(state):
    return (
        "output_guardrail"
        if state.get("approval_status") == "approved"
        else "end"
    )


async def mcp_research_node(state):
    return await run_travel_mcp_tools(state["request"])


def build_graph():
    workflow = StateGraph(TravelState)

    workflow.add_node("input_guardrail", input_guardrail)
    workflow.add_node("supervisor", supervisor_agent)
    workflow.add_node("mcp_research", mcp_research_node)

    workflow.add_node("destination", destination_agent)
    workflow.add_node("accommodation", accommodation_agent)
    workflow.add_node("transportation", transportation_agent)
    workflow.add_node("activities", activities_agent)

    workflow.add_node("synthesis", synthesis_agent)
    workflow.add_node("human_review", human_review_node)
    workflow.add_node("output_guardrail", output_guardrail)

    workflow.add_edge(START, "input_guardrail")

    workflow.add_conditional_edges(
        "input_guardrail",
        route_after_input_guardrail,
        {
            "supervisor": "supervisor",
            "end": END,
        },
    )

    workflow.add_edge("supervisor", "mcp_research")
    workflow.add_edge("mcp_research", "destination")
    workflow.add_edge("destination", "accommodation")
    workflow.add_edge("accommodation", "transportation")
    workflow.add_edge("transportation", "activities")
    workflow.add_edge("activities", "synthesis")
    workflow.add_edge("synthesis", "human_review")

    workflow.add_conditional_edges(
        "human_review",
        route_after_human_review,
        {
            "output_guardrail": "output_guardrail",
            "end": END,
        },
    )

    workflow.add_edge("output_guardrail", END)

    return workflow.compile(checkpointer=MemorySaver())
