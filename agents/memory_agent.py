def memory_agent(state):

    history = state.get("conversation_history", [])

    if len(history) == 0:
        state["response"] = "No previous conversation found."
    else:
        state["response"] = (
            f"Your previous support issue was:\n\n{history[-1]}"
        )

    return state