import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def get_gemini_client():

    key = os.getenv("GEMINI_API_KEY")

    print("\n========== GEMINI KEY ==========")
    print(key[:10] + "..." if key else "No Key Found")
    print("================================\n")

    return genai.Client(api_key=key)


def get_model_name():
    return "gemini-3.5-flash"