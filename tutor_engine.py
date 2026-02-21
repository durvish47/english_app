# tutor_engine.py

import requests
import json
from config import LLM_MODEL


def process_text(text, native_language, target_language, topic):

    prompt = f"""
You are a professional multilingual language tutor.

User Native Language: {native_language}
Target Language: {target_language}
Conversation Topic: {topic}

User said:
{text}

Tasks:
1. Correct grammar in target language.
2. Explain mistake clearly in English.
3. Explain mistake clearly in the user's native language.
4. If the user mixed native words, translate them.
5. Ask a relevant follow-up question based on the topic.
6. Create a natural voice-friendly response mixing native language and target language.

Respond ONLY in valid JSON format:

{{
  "correction": "",
  "explanation_en": "",
  "explanation_native": "",
  "follow_up": "",
  "voice_output": ""
}}
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": LLM_MODEL,
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()["response"]

        return json.loads(result)

    except Exception as e:
        return {
            "correction": "Error processing response.",
            "explanation_en": str(e),
            "explanation_native": "",
            "follow_up": "",
            "voice_output": "Sorry, something went wrong."
        }