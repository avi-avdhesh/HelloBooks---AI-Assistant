from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from .loader import load_documents


def create_vector_store():

    documents = load_documents()
    print("Loaded docs:", len(documents))
    for doc in documents:
      print(doc.metadata)
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    db = Chroma.from_documents(
        documents,
        embeddings,
        persist_directory="vector_db"
    )

    db.persist()

    return db




if __name__ == "__main__":
    create_vector_store()
