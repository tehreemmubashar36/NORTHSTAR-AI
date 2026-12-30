import sys
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SERVER_PATH = PROJECT_ROOT / "mcp_server" / "server.py"


async def run_travel_mcp_tools(request: dict) -> dict:
    """Connect to the local MCP server and execute its travel tools."""

    client = MultiServerMCPClient({
        "northstar_travel": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [str(SERVER_PATH)],
        }
    })

    tools = await client.get_tools()
    tool_map = {tool.name: tool for tool in tools}

    destination = request.get("destination", "Unknown")
    days = int(request.get("days", request.get("duration", 1)))
    travelers = int(request.get("travelers", 1))
    daily_budget = float(request.get("daily_budget_per_person", 100))
    travel_style = request.get("travel_style", "general")

    guide = await tool_map["get_destination_guide"].ainvoke({
        "destination": destination
    })

    budget = await tool_map["estimate_trip_budget"].ainvoke({
        "destination": destination,
        "days": days,
        "travelers": travelers,
        "daily_budget_per_person": daily_budget,
    })

    packing = await tool_map["create_packing_checklist"].ainvoke({
        "destination": destination,
        "days": days,
        "travel_style": travel_style,
    })

    return {
        "mcp_guide": guide,
        "mcp_budget": budget,
        "mcp_packing": packing,
    }
