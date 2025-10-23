import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Settings:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    POSTS_USER_ID: int = int(os.getenv("POSTS_USER_ID", "2"))
    MAX_POSTS_PER_USER: int = int(os.getenv("MAX_POSTS_PER_USER", "3"))
    API_BASE_URL: str = "https://jsonplaceholder.typicode.com"
    CACHE_TTL: int = 300

    @classmethod
    def validate(cls) -> None:
        if not cls.BOT_TOKEN:
            raise ValueError("BOT_TOKEN is required")
        if cls.MAX_POSTS_PER_USER < 1:
            raise ValueError("MAX_POSTS_PER_USER must be positive")


settings = Settings()