from rag.retriever import retrieve
from llm import llm


def billing_agent(state):

    query = state["query"]

    context = retrieve(query)

    state["retrieved_context"] = context

    approval_words = [
        "refund",
        "cancel",
        "subscription cancellation",
        "compensation",
        "management"
    ]

    state["requires_approval"] = any(
        word in query.lower()
        for word in approval_words
    )

    prompt = f"""
You are the Billing Support Agent of ABC Technologies.

Use ONLY the information below.

Context:
{context}

Customer Question:
{query}

Instructions:
- Answer only using the context.
- Do not copy the documents.
- Be concise.
- If the request involves a refund, cancellation, compensation or escalation,
  inform the customer that the request requires supervisor approval before processing.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state