import os

from mem0 import Memory
from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

config = {
    "version": "v1.1",
    "embedder": {
        "provider": "openai",
        "config": { 
            "api_key": os.environ["GEMINI_API_KEY"],
            "model": "gemini-embedding-001",
            "openai_base_url": "https://generativelanguage.googleapis.com/v1beta/",
            "embedding_dims": 1536
        }
    },
    "llm": {
        "provider": "openai",
        "config": { 
            "api_key": os.environ["GEMINI_API_KEY"],
            "model": "gemini-3.6-flash",
            "openai_base_url": "https://generativelanguage.googleapis.com/v1beta/"
        }
    },
    "graph_store": {
        "provider": "neo4j",
        "config": {
            "url": os.environ["NEO4J_URL"],
            "username": os.environ["NEO4J_USERNAME"],
            "password": os.environ["NEO4J_PASSWORD"]
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333
        }
    }
}
print("Initializing Mem0...", flush=True)
mem_client = Memory.from_config(config)
print("Mem0 initialized successfully!", flush=True)

while True:

    user_query = input("> ")

    print("Searching memories...", flush=True)
    search_memory = mem_client.search(query=user_query, filters={"user_id": "khush"})
    print("Memory search completed!", flush=True)

    memories = [
        f"ID: {mem.get("id")}\nMemory: {mem.get("memory")}" for mem in search_memory.get("results")
    ]

    print("Found memories", memories)

    SYSTEM_PROMPT = f"""
     Here is the context about the user:
     {json.dumps(memories)}  
"""

    response = openai_client.chat.completions.create(
        model="gemini-3.6-flash",
        messages=[
            { "role": "system", "content": SYSTEM_PROMPT },
            { "role": "user", "content": user_query }
        ]
    )

    ai_response = response.choices[0].message.content

    print("AI:", ai_response)

    mem_client.add(
        user_id="khush",
        messages=[
            {"role": "user", "content": user_query },
            {"role": "assistant", "content": ai_response }
        ]
    )

    print("Memory has been saved...")
