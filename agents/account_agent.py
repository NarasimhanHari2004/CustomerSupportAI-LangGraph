from rag.retriever import retrieve
from llm import llm


def account_agent(state):

    query = state["query"]

    context = retrieve(query)

    state["retrieved_context"] = context

    if "close" in query.lower():
        state["requires_approval"] = True

    prompt = f"""
You are the Account Support Agent of ABC Technologies.

Use ONLY the information below.

Context:
{context}

Customer Question:
{query}

Instructions:
- Answer only using the given context.
- Do NOT copy the document.
- Give a short, professional answer.
- Use bullet points if needed.
- If it is a password reset query, explain the steps clearly.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state