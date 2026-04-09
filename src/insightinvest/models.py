from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class Episode(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    guid: str = Field(index=True, unique=True)
    title: str
    published_at: datetime = Field(index=True)
    audio_url: str
    transcript_status: str = Field(default="pending")
    transcript_text: Optional[str] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Insight(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    episode_id: int = Field(index=True, foreign_key="episode.id")
    summary: str
    key_takeaways: str
    market_themes: str
    risk_flags: str
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
