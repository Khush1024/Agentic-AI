import os

import speech_recognition as sr
from openai import OpenAI
import pyttsx3
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

def speak_text(text):
    engine = pyttsx3.init()
    
    # Optional: Adjust voice speed (default is usually around 200, 150-175 sounds more natural)
    engine.setProperty('rate', 175) 
    
    engine.say(text)
    engine.runAndWait()

def main():
    r = sr.Recognizer() # speech to text

    with sr.Microphone() as source: # Mic access
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 2

        SYSTEM_PROMPT = """
                    You are an expert voice agent. You are given the transcript of what
                    user has said using voice.
                    You need to output as if you are a voice agent and whatever you speak
                    will be converted back to audio using AI and played back to user.
        """

        messages = [{"role": "system", "content": SYSTEM_PROMPT}]

        while True:

            print("Speak something...")
            audio = r.listen(source)

            print("Processing audio... (STT)")

            stt = r.recognize_google(audio)
            messages.append({"role": "user", "content": stt})

            response = openai_client.chat.completions.create(
                model="gemini-3.5-flash-lite",
                messages=messages
            )

            print("AI response", response.choices[0].message.content)

            speak_text(response.choices[0].message.content)

main()        