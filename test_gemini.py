import os
from dotenv import load_dotenv

# Load .env variables (if any)
load_dotenv()

# ✅ Must be set BEFORE importing litellm
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY") or "YOUR_GEMINI_KEY_HERE"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "FALSE"

import litellm

# Test Gemini call
response = litellm.completion(
    model="gemini/gemini-1.5-flash",
    messages=[{"role": "user", "content": "Say hi from Gemini!"}],
)

print(response)

