import os
from dotenv import load_dotenv  #allows Python to load environment variables (like API keys) from a .env file.
import google.generativeai as genai   #official Google SDK to use Gemini models

load_dotenv() #Load .env file into memory
api_key = os.getenv("GOOGLE_API_KEY")  #Now os can read the and fetches the environment variable

if not api_key:
    raise ValueError("Please set the GOOGLE_GENAI_API_KEY environment variable.")


genai.configure(api_key=api_key)

model = genai.GenerativeModel("models/gemini-2.5-pro") #represents the Ai Model of Google
response = model.generate_content("Hello Gemini! Tell me the meaning of Krishna in one word.") #generate_content() send prompt to the model and gets response

print("\nGemini says 👇\n",response.text)

