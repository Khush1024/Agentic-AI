import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

print("1. Loading environment variables...")
load_dotenv()

# Verify key was loaded (prints only the first 4 characters for safety)
key = os.getenv("GEMINI_API_KEY")
print(f"2. API Key found: {bool(key)}")

client = genai.Client()

print("3. Sending request to Gemini...")
response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain how AI works in a few words",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="low")
    ),
)

print("4. Response received:")
print(response.text)
