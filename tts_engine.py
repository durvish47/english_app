# tts_engine.py

import edge_tts
import asyncio
import uuid
from config import VOICE_MAP, DEFAULT_VOICE


async def _generate(text, voice, path):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(path)


def generate_tts(text, native_language):

    voice = VOICE_MAP.get(native_language, DEFAULT_VOICE)

    filename = f"audio_{uuid.uuid4()}.mp3"

    asyncio.run(_generate(text, voice, filename))

    return filename