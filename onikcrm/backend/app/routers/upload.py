from fastapi import APIRouter, UploadFile, File, Depends
from ..db import get_db
from ..storage import upload_bytes_to_supabase
from ..models import Meeting
from sqlalchemy.orm import Session
import uuid

router = APIRouter(prefix="/v1/upload", tags=["upload"])

@router.post("/audio")
async def upload_audio(file: UploadFile = File(...), db: Session = Depends(get_db)):
    meeting_id = uuid.uuid4()
    path = f"{meeting_id}.m4a"
    content = await file.read()
    public_url = await upload_bytes_to_supabase(path, content, file.content_type or "audio/m4a")
    meeting = Meeting(id=meeting_id, title=file.filename or "Recording", audio_path=public_url, status="uploaded")
    db.add(meeting)
    db.commit()
    return {"meeting_id": str(meeting_id), "audio_url": public_url}
