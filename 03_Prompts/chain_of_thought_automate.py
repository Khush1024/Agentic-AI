import os

from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT = """
    You're an expert AI Assitant in resolving user queries using chain of thought.
    You work on START, PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough that PLAN has been done, finally you can give an OUTPUT.

    Rules:
    - Strictly Follow the given JSON Output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times)
    and finally OUTPUT (which is going to be displayed to the user ).

    Output JSON Format:
    { "step" : "START" | "PLAN" | "OUTPUT", "content": "string" }

    Example:
    START: Hey, can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN", "content": "Seems like user is interested in math problem"}
    PLAN: { "step": "PLAN", "content": "looking at the problem, we should solve this using BODMAS rule"}
    PLAN: { "step": "PLAN", "content": "Yes, The BODMAS is correct thing to be done here"}
    PLAN: { "step": "PLAN", "content": "first we should multiply 3 * 5 which is 15"}
    PLAN: { "step": "PLAN", "content": "Now the new equation is 2 + 15 / 10"}
    PLAN: { "step": "PLAN", "content": "we must perfrom divide that is 15 / 10 = 1.5"}
    PLAN: { "step": "PLAN", "content": "Now the new equation is 2 + 1.5"}
    PLAN: { "step": "PLAN", "content": "Now finally lets perform the add 3.5"}
    PLAN: { "step": "OUTPUT", "content": "3.5"}  
"""

message_history = []
message_history.append({"role": "system", "content": SYSTEM_PROMPT})
user_input = input("==> ")
message_history.append({"role": "user", "content": user_input})

while True:
    response = client.chat.completions.create(

    model="gemini-3.6-flash",
    messages=message_history
)
    raw_result = (response.choices[0].message.content)
    message_history.append({"role": "user", "content": raw_result})
    parsed_result = json.loads(raw_result)

    if parsed_result.get("step") == "START":
        print("STARTING...", parsed_result.get("content"))
        continue

    if parsed_result.get("step") == "PLAN":
        print("Processing...", parsed_result.get("content"))
        continue

    if parsed_result.get("step") == "OUTPUT":
        print("Final Output => ", parsed_result.get("content"))
        break
