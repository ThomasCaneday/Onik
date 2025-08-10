from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Meeting, Transcript, Note
from ..asr import transcribe_audio
from ..nlp import extract_structured

router = APIRouter(prefix="/v1/meetings", tags=["meetings"])

@router.get("")
def list_meetings(db: Session = Depends(get_db)):
    rows = db.query(Meeting).order_by(Meeting.id.desc()).limit(50).all()
    return [{"id": str(r.id), "title": r.title, "status": r.status} for r in rows]

@router.post("/{meeting_id}/process")
async def process_meeting(meeting_id: str, db: Session = Depends(get_db)):
    m = db.get(Meeting, meeting_id)
    if not m:
        return {"error": "not found"}
    m.status = "transcribing"
    db.commit()

    text = await transcribe_audio(m.audio_path)
    t = Transcript(meeting_id=m.id, text=text)
    db.add(t)
    db.commit()

    m.status = "extracting"
    db.commit()

    data = await extract_structured(text)
    n = Note(meeting_id=m.id, summary=data.get("summary",""), action_items=str(data.get("action_items",[])), attendees=str(data.get("attendees",[])), next_steps=data.get("next_steps",""))
    db.add(n)
    m.status = "ready"
    db.commit()

    return {"ok": True}

@router.get("/{meeting_id}")
def get_meeting(meeting_id: str, db: Session = Depends(get_db)):
    m = db.get(Meeting, meeting_id)
    t = db.query(Transcript).filter_by(meeting_id=meeting_id).first()
    n = db.query(Note).filter_by(meeting_id=meeting_id).first()
    return {
        "id": meeting_id,
        "title": m.title if m else None,
        "status": m.status if m else None,
        "transcript": t.text if t else None,
        "notes": {
            "summary": n.summary if n else None,
            "action_items": n.action_items if n else None,
            "attendees": n.attendees if n else None,
            "next_steps": n.next_steps if n else None,
        }
    }
