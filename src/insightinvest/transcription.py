from __future__ import annotations

import tempfile

import httpx
from openai import OpenAI


class TranscriptionService:
    def __init__(self, api_key: str | None, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def transcribe(self, audio_url: str) -> str:
        if not self.api_key:
            return ""

        client = OpenAI(api_key=self.api_key)
        with tempfile.NamedTemporaryFile(suffix=".mp3") as tmp:
            response = httpx.get(audio_url, timeout=120)
            response.raise_for_status()
            tmp.write(response.content)
            tmp.flush()

            with open(tmp.name, "rb") as audio_file:
                transcript = client.audio.transcriptions.create(
                    model=self.model,
                    file=audio_file,
                )

        return getattr(transcript, "text", "") or ""
