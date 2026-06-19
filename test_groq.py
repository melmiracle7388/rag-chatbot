from dotenv import load_dotenv
import os
from groq import Groq

# Load the .env file
load_dotenv()

# Get the API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("❌ ERROR: GROQ_API_KEY not found in .env file")
    exit()

print(f"✅ API key loaded (starts with: {api_key[:10]}...)")

# Try a simple API call
client = Groq(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": "Say 'Hello Mel, Groq is working!' and nothing else."}
        ],
        max_tokens=20
    )
    print("✅ API call successful!")
    print("Response:", response.choices[0].message.content)
except Exception as e:
    print(f"❌ API call failed: {e}")
