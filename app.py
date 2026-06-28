import uuid

from graph import graph_builder
from memory.sqlite_memory import memory_context

thread = str(uuid.uuid4())

config = {
    "configurable": {
        "thread_id": thread
    }
}

# Keep conversation history alive across user queries
conversation_history = []

with memory_context as memory:

    graph = graph_builder.compile(checkpointer=memory)

    print("=" * 60)
    print("ABC Technologies Customer Support")
    print("=" * 60)

    while True:

        query = input("\nCustomer: ")

        if query.lower() == "exit":
            break

        state = {
            "customer_name": "",
            "query": query,
            "intent": "",
            "retrieved_context": "",
            "response": "",
            "requires_approval": False,
            "approval_status": "",
            "conversation_history": conversation_history
        }

        result = graph.invoke(
            state,
            config=config
        )

        # Save updated history for the next query
        conversation_history = result.get("conversation_history", conversation_history)

        print("\nAssistant:")
        print(result["response"])