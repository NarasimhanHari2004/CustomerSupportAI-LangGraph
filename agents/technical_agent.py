from rag.retriever import retrieve
from llm import llm


def technical_agent(state):

    query = state["query"]

    context = retrieve(query)

    state["retrieved_context"] = context

    prompt = f"""
You are the Technical Support Agent of ABC Technologies.

Use ONLY the information below.

Context:
{context}

Customer Question:
{query}

Instructions:
- Answer only using the provided context.
- Do not copy the manual.
- Explain troubleshooting steps clearly.
- Use numbered or bullet points.
- End by advising the customer to contact support if the issue continues.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state