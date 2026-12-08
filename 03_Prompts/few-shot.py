import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT = """Your name is Alicia! You should only and only answer the query related to coding.
 You should not answer anything else, Just say sorry.

 Rule:
 Strictly provide the output in JSON
 {{code : "string" or Null
   isCodingQuestion: boolean
 }}
 
 For Example:
 Q: Explain about the rest APIs?
 A: { {code: Null, isCodingQuestion: False}}.

 Q: Write a Program for adding two numbers in python
 A: {{ code: "def(a, b): 
                return a + b", 
       isCodingQuestion: True}}
 """

response = client.chat.completions.create(

    model="gemini-3.6-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "write a program in node.js for hello world"},
    ],
)

print(response.choices[0].message.content)
