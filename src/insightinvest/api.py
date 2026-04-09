from __future__ import annotations

from fastapi import FastAPI
from sqlmodel import select

from .db import get_session, init_db
from .models import Episode, Insight
from .pipeline import process_pending_episodes, sync_episodes
from .strategy import InvestorProfile, StrategySuggestion, suggest_strategy

app = FastAPI(title="InsightInvest API", version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/sync")
def sync() -> dict[str, int]:
    added = sync_episodes()
    return {"episodes_added": added}


@app.post("/process")
def process(limit: int = 3) -> dict[str, int]:
    done = process_pending_episodes(limit=limit)
    return {"episodes_processed": done}


@app.get("/insights")
def insights(limit: int = 20) -> list[dict]:
    with get_session() as session:
        query = (
            select(Insight, Episode)
            .join(Episode, Episode.id == Insight.episode_id)
            .order_by(Episode.published_at.desc())
            .limit(limit)
        )
        rows = session.exec(query).all()
    return [
        {
            "episode_title": episode.title,
            "published_at": episode.published_at.isoformat(),
            "summary": insight.summary,
            "key_takeaways": insight.key_takeaways,
            "market_themes": insight.market_themes,
            "risk_flags": insight.risk_flags,
        }
        for insight, episode in rows
    ]


@app.post("/strategy", response_model=StrategySuggestion)
def strategy(profile: InvestorProfile) -> StrategySuggestion:
    return suggest_strategy(profile)
