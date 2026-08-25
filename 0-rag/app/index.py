from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# loading docs in memory
pdf_path = Path(__file__).parent / "data" / "or_queuing_theory.pdf"

loader = PyPDFLoader(pdf_path)

docs = loader.load()

# Chunking/ text splitting
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
chunks = text_splitter.split_documents(documents=docs)

# Embedding the chunks
embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    collection_name="or_collection",
    url="http://localhost:6333",
)
