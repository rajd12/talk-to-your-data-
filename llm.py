import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# If this name stops working, open aistudio.google.com and copy the name
# of a current "Flash" model from the model list into this line.
MODEL = "gemini-3.5-flash-lite"


def ask_llm(prompt, system=""):
    """Send a question to Gemini and return the answer as text."""
    for attempt in range(5):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system or None,
                    max_output_tokens=1000,
                ),
            )
            return response.text
        except Exception as e:
            busy = "429" in str(e) or "503" in str(e)
            if busy and attempt < 4:
                wait = 15 * (attempt + 1)  # waits 15s, 30s, 45s, 60s
                print("Server busy, retrying in", wait, "seconds...")
                time.sleep(wait)
                continue
            raise