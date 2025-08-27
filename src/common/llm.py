import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ OPENAI_API_KEY is missing. Add it to your .env file.")

# Create the OpenAI client (official SDK)
client = OpenAI(api_key=api_key)

def chat(prompt: str,
         system: str = "You are a concise, helpful assistant.",
         temperature: float = 0.2) -> str:
    """
    Send a prompt to the OpenAI Chat Completions API and return the text.
    """
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=temperature,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"
