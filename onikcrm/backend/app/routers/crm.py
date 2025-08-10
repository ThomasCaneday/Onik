from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Meeting, Note
from ..config import settings
import httpx

router = APIRouter(prefix="/v1/crm", tags=["crm"])

@router.post("/{meeting_id}/hubspot-note")
async def hubspot_note(meeting_id: str, db: Session = Depends(get_db)):
    m = db.get(Meeting, meeting_id)
    n = db.query(Note).filter_by(meeting_id=meeting_id).first()
    if not (m and n):
        return {"error": "missing meeting or notes"}

    content = f"Summary:\n{n.summary}\n\nNext steps: {n.next_steps}\n\nAction items: {n.action_items}"

    payload = {"properties": {"hs_note_body": content}}
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post("https://api.hubapi.com/crm/v3/objects/notes",
                              headers={"Authorization": f"Bearer {settings.hubspot_token}", "Content-Type": "application/json"},
                              json=payload)
        r.raise_for_status()
        return r.json()
