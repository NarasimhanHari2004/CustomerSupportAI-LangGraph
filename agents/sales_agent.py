from rag.retriever import retrieve
from llm import llm


def sales_agent(state):

    query = state["query"]

    context = retrieve(query)

    state["retrieved_context"] = context

    prompt = f"""
You are the Sales Support Agent of ABC Technologies.

Use ONLY the information given below.

Context:
{context}

Customer Question:
{query}

Instructions:
- Answer only using the context.
- Do not copy the entire document.
- Give a concise and professional answer.
- Use bullet points where appropriate.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state