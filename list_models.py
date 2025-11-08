import google.generativeai as genai

genai.configure(api_key="AIzaSyBeQg68kyXJO7ojnJrBfp8g7KfV6NP69V0")

print("Available Gemini models for your key:\n")

for model in genai.list_models():
    if "generateContent" in model.supported_generation_methods:
        print(model.name)
