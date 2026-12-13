---
title: AI Content Studio CC 2026
emoji: ✨
colorFrom: indigo
colorTo: purple
sdk: docker
app_port: 7860
pinned: false
---

# ✨ AI Content Studio — Multimodal Cloud AI Suite

Aplikasi web berbasis **Cloud Computing & Multimodal AI** yang membantu kreator konten dan UMKM memproduksi materi digital secara instan dalam satu dashboard terpadu, berjalan di dalam container Docker.

- **Nama**: Aditya Rizki Maulana
- **NIM**: 23670034
- **Mata Kuliah**: Komputasi Awan / Cloud Computing (2026)

---

## Deskripsi & Fitur Utama

Aplikasi ini mengintegrasikan 6 layanan kecerdasan buatan (*Multimodal AI*) menggunakan arsitektur **FastAPI Orchestrator** yang terhubung ke berbagai *Cloud AI API* melalui manajemen environment variable yang aman:

| No | Fitur AI | Provider / Engine | Model | Kegunaan |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Chatbot LLM (Wajib)** | Groq Cloud API | `llama-3.3-70b-versatile` | Brainstorming ide konten, skrip TikTok/Reels, dan copywriting |
| 2 | **Image to Text & Auto Caption** | Google Gemini API | `gemini-2.5-flash` | Analisis visual gambar & pembuatan caption otomatis + hashtag |
| 3 | **Text to Image** | Pollinations.ai | `Flux` | Pembuatan aset ilustrasi dan visual produk dari teks |
| 4 | **Audio to Text (STT)** | Groq Cloud API | `whisper-large-v3-turbo` | Transkrip rekaman suara mikrofon maupun file audio |
| 5 | **Text to Audio (TTS)** | Microsoft Edge TTS | `edge-tts` Neural | Konversi skrip narasi menjadi suara *voice-over* MP3 |
| 6 | **Multi-Language Translator** | Groq Cloud API | `llama-3.3-70b-versatile` | Terjemahan multibahasa dengan penyesuaian *tone* media sosial |

---

## Struktur Project

```text
ai-content-studio/
├── app/
│   ├── __init__.py
│   ├── main.py                  # Backend FastAPI Orchestrator & routing API
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py       # Service Chatbot LLM & Multi-Language Translate
│   │   ├── vision_service.py    # Service Image to Text & Auto Caption
│   │   ├── audio_service.py     # Service Speech-to-Text & Text-to-Speech
│   │   └── image_service.py     # Service Text to Image
│   └── static/
│       └── index.html           # Dashboard Frontend (Tailwind CSS + Vanilla JS)
├── temp_audio/                  # Folder sementara file audio TTS
├── .env                         # API Keys (tidak di-push ke GitHub)
├── .gitignore
├── requirements.txt             # Daftar library Python
├── Dockerfile                   # Resep membangun Docker image
├── docker-compose.yml           # Konfigurasi menjalankan container
└── README.md                    # Dokumentasi proyek