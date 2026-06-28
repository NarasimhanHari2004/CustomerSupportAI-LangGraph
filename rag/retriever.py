from rag.vector_store import get_vector_store
db = get_vector_store()


def retrieve(query):

    docs = db.similarity_search(query, k=3)

    context = ""

    for d in docs:

        context += d.page_content + "\n"

    return context