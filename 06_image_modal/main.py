import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = openai_client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role": "user", "content": [
            {"type": "text", "text": "Generate a caption for this image"},
            {"type": "image_url", "image_url": 
             {"url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/03/Manali_City.jpg/1280px-Manali_City.jpg"}
            } 
        ]},
    ],
)

print(response.choices[0].message.content)