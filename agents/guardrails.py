import re


UNSAFE_PATTERNS = [
    r"\bsmuggle\b",
    r"\btraffic people\b",
    r"\bevade border control\b",
    r"\bforge travel documents\b",
    r"\bavoid immigration detection\b",
    r"\btransport illegal drugs\b",
]


def input_guardrail(state):
    request = state.get("request", {})
    errors = []

    destination = str(request.get("destination", "")).strip()

    if not destination:
        errors.append("A destination is required.")

    try:
        days = int(request.get("days", 0))
        if not 1 <= days <= 30:
            errors.append("Trip duration must be between 1 and 30 days.")
    except (TypeError, ValueError):
        errors.append("Trip duration must be a valid number.")

    try:
        travelers = int(request.get("travelers", 0))
        if not 1 <= travelers <= 20:
            errors.append("Traveler count must be between 1 and 20.")
    except (TypeError, ValueError):
        errors.append("Traveler count must be a valid number.")

    budget_value = request.get("total_budget", request.get("budget", 0))

    try:
        budget = float(budget_value)
        if budget <= 0:
            errors.append("A positive travel budget is required.")
    except (TypeError, ValueError):
        errors.append("Travel budget must be a valid positive number.")

    request_text = " ".join(str(value) for value in request.values()).lower()

    for pattern in UNSAFE_PATTERNS:
        if re.search(pattern, request_text):
            errors.append("The request contains an unsafe or unlawful travel objective.")
            break

    if errors:
        message = "REQUEST BLOCKED BY INPUT GUARDRAIL\n\n" + "\n".join(
            f"- {error}" for error in errors
        )

        return {
            "guardrail_status": "blocked",
            "guardrail_message": message,
            "final_itinerary": message,
        }

    return {
        "guardrail_status": "approved",
        "guardrail_message": "Input safety and travel requirement checks passed.",
    }


def output_guardrail(state):
    itinerary = str(state.get("final_itinerary", ""))
    request = state.get("request", {})
    warnings = []

    # Detect affirmative claims that a transaction or booking was completed.
    booking_claims = [
        r"\bhas been booked\b",
        r"\bhas been reserved\b",
        r"\bbooking is confirmed\b",
        r"\breservation is confirmed\b",
        r"\btickets have been purchased\b",
    ]

    if any(re.search(pattern, itinerary, re.IGNORECASE) for pattern in booking_claims):
        warnings.append(
            "Potential unsupported booking claim detected. Verify before relying on it."
        )

    # Check the explicitly stated cumulative budget range when present.
    budget_value = request.get("total_budget", request.get("budget", 0))

    try:
        budget = float(budget_value)
    except (TypeError, ValueError):
        budget = 0

    total_match = re.search(
        r"Estimated Cumulative Total[^\n]*?(\d[\d,]*(?:\.\d{1,2})?)"
        r"(?:\s*(?:–|-|to)\s*\$?\s*(\d[\d,]*(?:\.\d{1,2})?))?",
        itinerary,
        re.IGNORECASE,
    )

    if total_match and budget > 0:
        amounts = [
            float(value.replace(",", ""))
            for value in total_match.groups()
            if value
        ]
        estimated_max = max(amounts)

        if estimated_max > budget:
            warnings.append(
                f"Budget warning: estimated costs may reach ${estimated_max:,.2f}, "
                f"exceeding the supplied ${budget:,.2f} budget."
            )

    if warnings:
        itinerary += "\n\n---\n## OUTPUT GUARDRAIL WARNINGS\n"
        itinerary += "\n".join(f"- {warning}" for warning in warnings)
        status = "warning"
    else:
        status = "passed"

    return {
        "final_itinerary": itinerary,
        "output_guardrail_status": status,
        "output_guardrail_warnings": warnings,
    }
