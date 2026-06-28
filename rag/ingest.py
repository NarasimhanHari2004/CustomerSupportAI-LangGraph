import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from rag.vector_store import get_vector_store
DOC_PATH = "docs"

documents = []

for file in os.listdir(DOC_PATH):

    with open(os.path.join(DOC_PATH, file), encoding="utf8") as f:

        text = f.read()

        documents.append(
            Document(
                page_content=text,
                metadata={"source": file}
            )
        )

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

db = get_vector_store()

db.add_documents(chunks)

print("Knowledge Base Created.")