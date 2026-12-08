import os

from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

embedding_model = OpenAIEmbeddings(
    model="gemini-embedding-001",
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    check_embedding_ctx_length=False # Important: prevents OpenAI's local tiktoken tokenizer from failing on Gemini models
)

vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name = "learning_rag",
    embedding=embedding_model
)

def process_query(query:str):
    print("searching chunks", query)
    search_results = vector_db.similarity_search(query=query)

    context = "\n\n\n".join([f"Page Content: {result.page_content}\n Page Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}" for result in search_results])

    SYSTEM_PROMPT = f"""
        You are a helpful AI Assistant who answers user query based on the available
        context retrieved from a PDF file along with page_contents and page number.

        You should only answer the user based on the following context and navigate
        the user to open the right page number to know more.

        Context: {context} 
    """

    response = openai_client.chat.completions.create(
    model="gemini-3.6-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": query},
    ],
)

    return response.choices[0].message.content                         