import httpx
from .config import settings

async def upload_bytes_to_supabase(path: str, content: bytes, content_type: str="audio/m4a"):
    url = f"{settings.supabase_url}/storage/v1/object/{settings.supabase_bucket}/{path}"
    headers = {
        "Authorization": f"Bearer {settings.supabase_service_key}",
        "Content-Type": content_type,
        "x-upsert": "true",
    }
    async with httpx.AsyncClient(timeout=120) as client:
        r = await client.post(url, headers=headers, content=content)
        r.raise_for_status()
        return f"{settings.supabase_url}/storage/v1/object/public/{settings.supabase_bucket}/{path}"
