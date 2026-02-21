# main.py

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil
import uuid
from whisper_engine import transcribe_audio
from tutor_engine import process_text
from tts_engine import generate_tts
import requests
import subprocess
from config import LLM_MODEL

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/voice")
async def voice_chat(
    file: UploadFile = File(...),
    native_language: str = Form(...),
    target_language: str = Form(...),
    topic: str = Form(...)
):

    # Save audio file
    file_id = f"{uuid.uuid4()}.wav"

    with open(file_id, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Step 1: Transcribe
    transcript = transcribe_audio(file_id)

    # Step 2: Process via LLM
    response = process_text(
        transcript,
        native_language,
        target_language,
        topic
    )

    # Step 3: Generate TTS
    audio_path = generate_tts(
        response["voice_output"],
        native_language
    )

    return {
        "transcript": transcript,
        "correction": response["correction"],
        "explanation_en": response["explanation_en"],
        "explanation_native": response["explanation_native"],
        "follow_up": response["follow_up"],
        "audio": audio_path
    }

@app.get("/status")
def system_status():

    status = {
        "api": "running",
        "ollama": "unknown",
        "llm_model": LLM_MODEL,
        "whisper": "unknown",
        "tts": "unknown"
    }

    # 🔹 Check Ollama
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code == 200:
            models = response.json().get("models", [])
            model_names = [m["name"] for m in models]

            if LLM_MODEL in model_names:
                status["ollama"] = "running"
            else:
                status["ollama"] = "model_not_loaded"
        else:
            status["ollama"] = "not_running"
    except:
        status["ollama"] = "not_running"

    # 🔹 Check Whisper properly
    try:
        import whisper
        status["whisper"] = "available"
    except Exception:
        status["whisper"] = "not_available"

    # 🔹 Check Edge TTS
    try:
        import edge_tts
        status["tts"] = "available"
    except:
        status["tts"] = "not_available"

    return status