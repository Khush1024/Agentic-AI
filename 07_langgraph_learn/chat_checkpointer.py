import os

from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.mongodb import MongoDBSaver
from dotenv import load_dotenv

load_dotenv()

llm = init_chat_model(
    "gemini-3.6-flash",
    model_provider="openai",
    openai_api_key=os.environ["GEMINI_API_KEY"],
    openai_api_base="https://generativelanguage.googleapis.com/v1beta/"
)

class State(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

def compile_graph_with_checkpointer(checkpointer):
    return graph_builder.compile(checkpointer=checkpointer)
    
DB_URI = os.environ["MONGODB_URI"]
with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph_with_checkpointer = compile_graph_with_checkpointer(checkpointer=checkpointer)

    config = {
        "configurable": {
            "thread_id": "john" #user_id
        }
    }

    for chunk in graph_with_checkpointer.stream(({"messages": ["what is my name ?"]}), config, stream_mode="values"):
        chunk["messages"][-1].pretty_print()
