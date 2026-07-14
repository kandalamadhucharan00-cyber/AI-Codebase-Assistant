import os
from pathlib import Path
from dotenv import load_dotenv

# Resolve the backend directory (root of backend package)
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Load environment variables from .env if present
env_path = BASE_DIR / ".env"
if env_path.exists():
    load_dotenv(dotenv_path=env_path)
else:
    # Try loading from system env if .env is missing
    load_dotenv()


class Settings:
    """
    Application configuration setting definitions.
    Provides fallback defaults for development setups.
    """
    PROJECT_NAME: str = "AI Codebase Assistant"
    ENV: str = os.getenv("ENV", "development")
    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", "8000"))
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_JSON: bool = os.getenv("LOG_JSON", "false").lower() == "true"

    # Google Gemini API Key
    GEMINI_API_KEY: str | None = os.getenv("GEMINI_API_KEY")

    # CORS / networking
    CORS_ORIGINS: list[str] = [
        origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost").split(",") if origin.strip()
    ]
    ALLOWED_HOSTS: list[str] = [
        host.strip() for host in os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1,0.0.0.0").split(",") if host.strip()
    ]

    @property
    def is_development(self) -> bool:
        return self.ENV.lower() == "development"

    @property
    def is_production(self) -> bool:
        return self.ENV.lower() == "production"


# Instantiate settings singleton
settings = Settings()
