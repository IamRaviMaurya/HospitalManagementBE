from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Baba Bholenath Hospital Backend"
    DATABASE_URL: str = "sqlite:///./hms_database.db"
    
    # CORS Origins (Allow front-end Vite local server)
    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
    ]

    class Config:
        case_sensitive = True

settings = Settings()
