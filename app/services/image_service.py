import urllib.parse
import random

def generate_image_url(prompt: str, width: int = 1024, height: int = 1024) -> str:
    """
    Menghasilkan URL gambar dari Pollinations.ai (Gratis tanpa API Key).
    Menggunakan seed acak agar setiap generasi memberikan variasi baru.
    """
    encoded_prompt = urllib.parse.quote(prompt)
    seed = random.randint(1, 999999)
    image_url = (
        f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        f"?width={width}&height={height}&seed={seed}&nologo=true"
    )
    return image_url