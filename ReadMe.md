# 🧠 Google Gemini vs LangChain Wrapper Integration

This README explains the **difference** between using **Google’s official SDK** and the **LangChain wrapper** to interact with the **Gemini API**.  
These examples are part of the `GEN-AI_LangChainModels` project.

---

## ⚙️ Difference Summary

| No. | Google SDK (Direct Call) | LangChain Wrapper |
|-----|---------------------------|-------------------|
| 1️⃣ | Calls Google’s SDK directly using the official client (`google-generativeai`) | Uses LangChain’s high-level wrapper that internally calls Google’s Gemini API |
| 2️⃣ | API key is configured manually using `os.getenv()` and `genai.configure(api_key=...)` | Automatically loads the API key from `.env` — LangChain handles setup and authentication |
| 3️⃣ | You must directly call Google’s class **`GenerativeModel`** and specify the **exact endpoint name** (e.g., `"models/gemini-2.0-flash"`) | You use **`ChatGoogleGenerativeAI`**, which abstracts endpoint handling internally |
| 4️⃣ | Prompts are sent using **`generate_content()`** | Prompts are sent using **`invoke()`**, LangChain’s unified interface across all models |
| 5️⃣ | If you switch to another model or provider, you must rewrite request logic | If you switch models or providers, you only change the client — your logic stays the same ✅ |

---

## 💡 Code Comparison With_LangChain vs Without_LangChain

 Direct_GeminiAPI vs LangChain_Integrated 


