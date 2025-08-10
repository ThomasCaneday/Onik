import httpx, json
from .config import settings

EXTRACT_PROMPT = (
    "You are an assistant that extracts structured sales meeting data. "
    "Given a transcript, return concise JSON with keys: summary, action_items (array), attendees (array of names/emails if present), next_steps (string). "
    "Be brief and actionable."
)

async def extract_structured(transcript_text: str) -> dict:
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": EXTRACT_PROMPT},
            {"role": "user", "content": transcript_text[:16000]},
        ],
        "temperature": 0.2,
    }
    async with httpx.AsyncClient(timeout=120) as client:
        r = await client.post("https://api.openai.com/v1/chat/completions",
                              headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                              json=payload)
        r.raise_for_status()
        content = r.json()["choices"][0]["message"]["content"]
        try:
            return json.loads(content)
        except Exception:
            return {"summary": content, "action_items": [], "attendees": [], "next_steps": ""}
