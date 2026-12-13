import os
from google import genai
from PIL import Image
import io

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_and_caption(image_bytes: bytes, platform: str = "Instagram") -> str:
    img = Image.open(io.BytesIO(image_bytes))
    prompt = (
        f"Analisis gambar ini secara detail (objek, suasana, dan pesan visual). "
        f"Lalu buatkan 3 pilihan caption {platform} yang menarik (gaya santai, profesional, dan storytelling) "
        f"lengkap dengan rekomendasi hashtag yang relevan dalam Bahasa Indonesia."
    )
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[img, prompt]
    )
    return response.text