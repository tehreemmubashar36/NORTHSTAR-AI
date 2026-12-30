from langgraph.types import interrupt


def extract_text(value):
    """Convert LangChain/MCP content blocks into readable text."""

    if isinstance(value, str):
        return value

    if isinstance(value, list):
        parts = []

        for item in value:
            if isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(item.get("text", ""))
            elif isinstance(item, str):
                parts.append(item)

        return "\n\n".join(part for part in parts if part)

    if isinstance(value, dict):
        if "text" in value:
            return str(value["text"])

    return str(value)


def human_review_node(state):
    itinerary = extract_text(state.get("final_itinerary", ""))

    decision = interrupt({
        "message": "NORTHSTAR requires human approval.",
        "itinerary": itinerary,
        "options": ["approve", "edit", "reject"],
    })

    if not isinstance(decision, dict):
        return {
            "approval_status": "rejected",
            "approval_message": "Invalid human review response.",
        }

    action = decision.get("action", "").lower()

    if action == "reject":
        return {
            "approval_status": "rejected",
            "approval_message": "The itinerary was rejected by the human reviewer.",
        }

    if action in ("approve", "edit"):
        edited = decision.get("edited_itinerary")

        if action == "edit" and not edited:
            return {
                "approval_status": "rejected",
                "approval_message": "Edited itinerary cannot be empty.",
            }

        return {
            "approval_status": "approved",
            "approval_message": (
                "Edited itinerary approved."
                if edited
                else "Original itinerary approved."
            ),
            **({"final_itinerary": edited} if edited else {}),
        }

    return {
        "approval_status": "rejected",
        "approval_message": "Unknown review action. Workflow stopped.",
    }
