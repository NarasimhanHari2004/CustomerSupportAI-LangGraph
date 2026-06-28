from state import CustomerSupportState


def classify_intent(state: CustomerSupportState):

    query = state["query"].lower()

    if any(word in query for word in [
        "price",
        "pricing",
        "subscription",
        "plan",
        "buy"
    ]):

        state["intent"] = "sales"

    elif any(word in query for word in [
        "login",
        "error",
        "crash",
        "install",
        "configuration",
        "bug"
    ]):

        state["intent"] = "technical"

    elif any(word in query for word in [
        "refund",
        "invoice",
        "payment",
        "billing"
    ]):

        state["intent"] = "billing"

    elif any(word in query for word in [
        "password",
        "account",
        "profile",
        "activate",
        "deactivate"
    ]):

        state["intent"] = "account"

    elif "previous" in query:

        state["intent"] = "memory"

    else:

        state["intent"] = "general"

    return state