from pydantic import BaseModel
import os

class Settings(BaseModel):
    app_env: str = os.getenv("APP_ENV", "dev")
    app_origin: str = os.getenv("APP_ORIGIN", "*")
    supabase_url: str = os.getenv("SUPABASE_URL", "")
    supabase_anon_key: str = os.getenv("SUPABASE_ANON_KEY", "")
    supabase_service_key: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
    supabase_bucket: str = os.getenv("SUPABASE_BUCKET", "audio")
    database_url: str = os.getenv("DATABASE_URL", "")
    redis_url: str = os.getenv("REDIS_URL", "")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    hubspot_token: str = os.getenv("HUBSPOT_TOKEN", "")
    cors_origins: str = os.getenv("CORS_ORIGINS", "*")

settings = Settings()
