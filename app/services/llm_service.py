import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Daftar model Groq aktif (akan mencoba berurutan jika ada yang deprecated)
GROQ_MODELS = [
    "openai/gpt-oss-120b",
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "llama-3.1-8b-instant",
]

def _generate_with_fallback(messages: list, temperature: float = 0.7) -> str:
    last_error = None
    for model_name in GROQ_MODELS:
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=temperature
            )
            return response.choices[0].message.content
        except Exception as e:
            last_error = e
            if "model_not_found" in str(e) or "decommissioned" in str(e):
                continue
            raise e
    raise last_error

def chat_assistant(message: str, history: list = None) -> str:
    messages = [
        {
            "role": "system",
            "content": "Kamu adalah AI Content Strategist profesional. Bantu pengguna membuat ide konten, skrip video pendek (TikTok/Reels), dan copywriting yang menarik dalam bahasa yang ringkas dan praktis."
        }
    ]
    if history:
        messages.extend(history)
    messages.append({"role": "user", "content": message})

    return _generate_with_fallback(messages, temperature=0.7)

def translate_content(text: str, target_lang: str, tone: str = "natural") -> str:
    prompt = f"Terjemahkan teks berikut ke bahasa {target_lang} dengan gaya bahasa {tone} yang cocok untuk media sosial. Berikan langsung hasil terjemahannya saja:\n\n{text}"
    messages = [{"role": "user", "content": prompt}]
    return _generate_with_fallback(messages, temperature=0.3)