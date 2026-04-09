import os

from pydantic import BaseModel, Field


class Settings(BaseModel):
    podcast_rss_url: str = Field(
        default=os.getenv(
            "PODCAST_RSS_URL",
            "https://podcasts.apple.com/us/podcast/monday-market-moves/id1233895598",
        )
    )
    database_url: str = Field(default=os.getenv("DATABASE_URL", "sqlite:///insightinvest.db"))
    openai_api_key: str | None = Field(default=os.getenv("OPENAI_API_KEY"))
    openai_transcription_model: str = Field(
        default=os.getenv("OPENAI_TRANSCRIPTION_MODEL", "gpt-4o-mini-transcribe")
    )
    openai_summary_model: str = Field(default=os.getenv("OPENAI_SUMMARY_MODEL", "gpt-4.1-mini"))


settings = Settings()
