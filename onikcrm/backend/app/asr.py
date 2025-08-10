import httpx, os
from .config import settings

async def transcribe_audio(file_url: str) -> str:
    # Simple approach: download and send to OpenAI Whisper
    async with httpx.AsyncClient(timeout=120) as client:
        audio = await client.get(file_url)
        files = {"file": ("audio.m4a", audio.content, "audio/m4a")}
        data = {"model": "whisper-1"}
        r = await client.post("https://api.openai.com/v1/audio/transcriptions",
                              headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                              data=data, files=files)
        r.raise_for_status()
        j = r.json()
        return j.get("text", "")
