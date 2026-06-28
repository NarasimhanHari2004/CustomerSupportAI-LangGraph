def save_memory(state):

    history = state.get("conversation_history", [])

    history.append(state["query"])

    state["conversation_history"] = history

    return state