from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# 1. Cargar documento
loader = TextLoader("knowledge/policies.txt", encoding="utf-8")
documents = loader.load()

# 2. Dividir en fragmentos
splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

# 3. Modelo de embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# 4. Crear base vectorial
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print(f"Se almacenaron {len(chunks)} fragmentos.")