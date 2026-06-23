from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str = "DocMind AI"

    DEBUG: bool = True

    UPLOAD_FOLDER: str = "uploads"

    GROQ_API_KEY: str

    GROQ_MODEL: str = "llama-3.3-70b-versatile"

    class Config:
        env_file = ".env"


settings = Settings()