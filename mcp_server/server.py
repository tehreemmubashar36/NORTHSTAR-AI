from mcp.server.fastmcp import FastMCP

mcp = FastMCP("NORTHSTAR Travel Tools")


@mcp.tool()
def get_destination_guide(destination: str) -> dict:
    """Return a starter travel guide for a destination."""
    guides = {
        "istanbul": {
            "country": "TÃ¼rkiye",
            "highlights": ["Hagia Sophia", "Blue Mosque", "Grand Bazaar", "Bosphorus"],
            "transport": "Metro, tram, ferry and airport shuttle",
            "note": "Check current entry requirements and local opening hours."
        },
        "paris": {
            "country": "France",
            "highlights": ["Eiffel Tower", "Louvre Museum", "Notre-Dame", "Montmartre"],
            "transport": "Metro, RER trains and buses",
            "note": "Check museum reservations and current transport updates."
        },
        "london": {
            "country": "United Kingdom",
            "highlights": ["British Museum", "Tower of London", "Westminster", "Hyde Park"],
            "transport": "Underground, buses and national rail",
            "note": "Check current attraction schedules and transport fares."
        },
        "tokyo": {
            "country": "Japan",
            "highlights": ["Shibuya", "Asakusa", "Meiji Shrine", "Tokyo Skytree"],
            "transport": "Metro and Japan Rail services",
            "note": "Check route options and attraction booking requirements."
        },
    }

    key = destination.strip().lower()
    return guides.get(key, {
        "country": "Please verify",
        "highlights": ["Research local landmarks, museums and cultural areas"],
        "transport": "Check local public transport options",
        "note": "No destination-specific guide is available in this starter tool."
    })


@mcp.tool()
def estimate_trip_budget(
    destination: str,
    days: int,
    travelers: int,
    daily_budget_per_person: float
) -> dict:
    """Calculate a user-provided daily budget estimate. This is not a live price quote."""
    total = max(days, 0) * max(travelers, 0) * max(daily_budget_per_person, 0)
    return {
        "destination": destination,
        "days": days,
        "travelers": travelers,
        "daily_budget_per_person": daily_budget_per_person,
        "estimated_total": round(total, 2),
        "currency": "USD",
        "disclaimer": "Calculation based only on the user's supplied daily budget; not a live travel price."
    }


@mcp.tool()
def create_packing_checklist(
    destination: str,
    days: int,
    travel_style: str
) -> dict:
    """Create a basic packing checklist for a trip."""
    items = [
        "Passport and required travel documents",
        "Phone and charger",
        "Power adapter suitable for the destination",
        "Medication and personal essentials",
        "Comfortable walking shoes",
        "Weather-appropriate clothing",
        "Travel insurance details"
    ]
    if days >= 7:
        items.append("Laundry supplies or a plan for laundry")
    if "adventure" in travel_style.lower():
        items.extend(["Day backpack", "Reusable water bottle", "Outdoor clothing"])

    return {
        "destination": destination,
        "trip_days": days,
        "packing_checklist": items
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
