# test_pipeline.py

from whisper_engine import transcribe_audio
from tutor_engine import process_text
from tts_engine import generate_tts

native_language = "Hindi"
target_language = "English"
topic = "Daily Conversation"

# Use any short wav file in your folder
audio_file = "test.wav"

print("Transcribing...")
text = transcribe_audio(audio_file)
print("Transcript:", text)

print("Generating response...")
response = process_text(text, native_language, target_language, topic)
print(response)

print("Generating voice...")
audio = generate_tts(response["voice_output"], native_language)
print("Audio saved:", audio)