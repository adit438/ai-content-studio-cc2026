import os
import uuid
import edge_tts
from groq import Groq

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def speech_to_text(audio_file_path: str) -> str:
    with open(audio_file_path, "rb") as file:
        transcription = groq_client.audio.transcriptions.create(
            file=(os.path.basename(audio_file_path), file.read()),
            model="whisper-large-v3-turbo",
            response_format="text"
        )
    return transcription

async def text_to_speech(text: str, voice: str = "id-ID-GadisNeural") -> str:
    os.makedirs("temp_audio", exist_ok=True)
    output_path = f"temp_audio/{uuid.uuid4().hex}.mp3"
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)
    return output_path