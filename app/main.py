import os
import uuid
import traceback
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Muat environment variables dari file .env
load_dotenv()

# Import seluruh service modular
from app.services.llm_service import chat_assistant, translate_content
from app.services.vision_service import analyze_and_caption
from app.services.audio_service import speech_to_text, text_to_speech
from app.services.image_service import generate_image_url

app = FastAPI(
    title="AI Content Studio — Cloud Computing 2026",
    description="API Orchestrator untuk Chatbot LLM, Vision Auto-Caption, Text-to-Image, STT, TTS, dan Multi-Language Translator.",
    version="1.0.0"
)

# Konfigurasi CORS agar aman diakses dari berbagai origin/client
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================= SCHEMAS / REQUEST MODELS =================

class ChatRequest(BaseModel):
    message: str
    history: list = []

class TranslateRequest(BaseModel):
    text: str
    target_lang: str
    tone: str = "santai & menarik"

class TTSRequest(BaseModel):
    text: str
    voice: str = "id-ID-GadisNeural"


# ================= API ENDPOINTS =================

# Health check endpoint (berguna untuk monitoring Cloud / Docker)
@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "groq_configured": bool(os.getenv("GROQ_API_KEY")),
        "gemini_configured": bool(os.getenv("GEMINI_API_KEY"))
    }

# 1. Chatbot LLM (Wajib)
@app.post("/api/chat")
async def api_chat(req: ChatRequest):
    try:
        reply = chat_assistant(req.message, req.history)
        return {"reply": reply}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Gagal memproses chat: {str(e)}")

# 2. Image to Text & Auto Caption
@app.post("/api/image-caption")
async def api_image_caption(
    file: UploadFile = File(...),
    platform: str = Form("Instagram")
):
    try:
        image_bytes = await file.read()
        result = analyze_and_caption(image_bytes, platform)
        return {"result": result}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Gagal menganalisis gambar: {str(e)}")

# 3. Text to Image
@app.get("/api/text-to-image")
async def api_t2i(prompt: str, width: int = 1024, height: int = 1024):
    if not prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt gambar tidak boleh kosong.")
    try:
        image_url = generate_image_url(prompt, width=width, height=height)
        return {"image_url": image_url}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Gagal membuat gambar: {str(e)}")

# 4. Audio to Text (Speech-to-Text)
@app.post("/api/audio-to-text")
async def api_stt(file: UploadFile = File(...)):
    os.makedirs("temp_audio", exist_ok=True)
    ext = os.path.splitext(file.filename)[1] or ".webm"
    temp_path = f"temp_audio/stt_{uuid.uuid4().hex}{ext}"

    try:
        with open(temp_path, "wb") as f:
            f.write(await file.read())
        text = speech_to_text(temp_path)
        return {"transcript": text}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Gagal transkripsi audio: {str(e)}")
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

# 5. Text to Audio (Text-to-Speech)
@app.post("/api/text-to-audio")
async def api_tts(req: TTSRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Teks narasi tidak boleh kosong.")
    try:
        audio_path = await text_to_speech(req.text, req.voice)
        return FileResponse(audio_path, media_type="audio/mpeg", filename="voiceover.mp3")
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Gagal menghasilkan audio: {str(e)}")

# 6. Translate Multi-Language
@app.post("/api/translate")
async def api_translate(req: TranslateRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Teks terjemahan tidak boleh kosong.")
    try:
        result = translate_content(req.text, req.target_lang, req.tone)
        return {"translated_text": result}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Gagal menerjemahkan teks: {str(e)}")


# ================= STATIC FILES & FRONTEND =================

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
async def serve_frontend():
    return FileResponse("app/static/index.html")