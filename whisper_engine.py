
# whisper_engine.py

import subprocess

def transcribe_audio(path: str) -> str:
    try:
        result = subprocess.run(
            [
                "python",
                "-m",
                "whisper",
                path,
                "--model",
                "medium",
                "--language",
                "auto",
                "--fp16",
                "False"
            ],
            capture_output=True,
            text=True
        )

        output = result.stdout.strip()

        if not output:
            return "Could not transcribe audio."

        return output

    except Exception as e:
        return f"Transcription error: {str(e)}"