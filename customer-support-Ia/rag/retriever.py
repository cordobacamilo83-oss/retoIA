from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Modelo de embeddings (debe ser el mismo usado en ingest.py)
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Abrir la base vectorial ya creada
vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings,
)

# Crear el retriever
retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 2  # Número de fragmentos más relevantes
    }
)


def retrieve_context(query: str) -> str:
    """
    Recupera los documentos más relevantes para una consulta.
    """

    documents = retriever.invoke(query)

    context = "\n\n".join(
        doc.page_content
        for doc in documents
    )

    return context