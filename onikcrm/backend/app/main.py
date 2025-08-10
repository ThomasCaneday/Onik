from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .routers import upload, meetings, crm

app = FastAPI(title="OnikCRM API")

origins = [o.strip() for o in settings.cors_origins.split(",")] if settings.cors_origins else ["*"]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["*"], allow_headers=["*"], allow_credentials=True)

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(upload.router)
app.include_router(meetings.router)
app.include_router(crm.router)
