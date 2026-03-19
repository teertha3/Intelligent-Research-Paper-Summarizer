import os
from dotenv import load_dotenv
import google.generativeai as genai
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
load_dotenv(ROOT_DIR / ".env.local")

api_key = os.getenv("GEMINI_API_KEY")
print(f"🔑 Found key: {'✅ YES' if api_key else '❌ NO'}")

if api_key:
    genai.configure(api_key=api_key)
    
    # ✅ CORRECT MODEL NAMES for 2026 (Flash is now gemini-2.0-flash or gemini-2.5-flash) [web:17]
    model = genai.GenerativeModel("gemini-flash-latest")  # Experimental fast model
    response = model.generate_content("Test successful!")
    print("✅ API WORKS:", response.text[:150])
    
    # List available models
    print("\n📋 Available models:")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"  • {m.name}")
