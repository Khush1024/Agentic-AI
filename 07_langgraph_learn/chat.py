import os

from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict
from typing import Optional, Literal
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]

def chatbot(state: State):
    print("chatbot node", state)
    response = openai_client.chat.completions.create(
        model="gemini-3.6-flash",
        messages=[{"role": "user", "content": state.get("user_query")}]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def chatbot_gemini(state: State):
    print("chatbot gemini node", state)
    response = openai_client.chat.completions.create(
        model="gemini-3.5-flash",
        messages=[{"role": "user", "content": state.get("user_query")}]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def evaluate_response(state: State) -> Literal["chatbot_gemini", "endnode"]:
    print("evaluate node", state)
    if True:
        return "endnode"
    
    return "chatbot_gemini"

def endnode(state: State):
    print("endnode node", state)
    return state

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("endnode", endnode)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evaluate_response)
graph_builder.add_edge("chatbot_gemini", "endnode")
graph_builder.add_edge("endnode", END)

graph = graph_builder.compile()
updated_state = graph.invoke(({"user_query": "Hi, what is 2 + 3"}))
print("\n\nupdated state", updated_state)