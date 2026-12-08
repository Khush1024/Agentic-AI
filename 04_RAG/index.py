import os
import time
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from dotenv import load_dotenv

load_dotenv()

pdf_path = Path(__file__).parent / "nodejs.pdf"

# Load this file in python program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

# Split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=3000,
    chunk_overlap=400
)

chunks = text_splitter.split_documents(documents=docs)

# Vector Embeddings
embedding_model = OpenAIEmbeddings(
    model="gemini-embedding-001",
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    check_embedding_ctx_length=False # Important: prevents OpenAI's local tiktoken tokenizer from failing on Gemini models
)

client = QdrantClient(url="http://localhost:6333")
collection_name = "learning_rag"

if not client.collection_exists(collection_name):
    sample_vector = embedding_model.embed_query("test")
    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=len(sample_vector), distance=Distance.COSINE),
    )

vector_store = QdrantVectorStore(
    client=client,
    collection_name=collection_name,
    embedding=embedding_model,
)

# 4. Upload in batches of 50 with a 65-second pause to stay under 100 RPM
batch_size = 50
for i in range(0, len(chunks), batch_size):
    batch = chunks[i : i + batch_size]
    vector_store.add_documents(batch)
    print(f"Indexed chunks {i + 1} to {min(i + batch_size, len(chunks))} of {len(chunks)}")
    
    if i + batch_size < len(chunks):
        print("Waiting 65 seconds for Gemini Free Tier rate limit...")
        time.sleep(65)

print("Indexing of documents done")

