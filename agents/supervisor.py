def supervisor(state):

    response = state["response"]

    if state["approval_status"] == "Rejected":

        return state

    response += "\n\n"

    response += (
        "Thank you for contacting ABC Technologies. "
        "If you need additional assistance, "
        "our support team is available 24×7."
    )

    state["response"] = response

    return state