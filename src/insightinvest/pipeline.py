from __future__ import annotations

from sqlmodel import select

from .config import settings
from .db import get_session
from .models import Episode, Insight
from .podcast import fetch_episodes
from .summarization import SummarizationService
from .transcription import TranscriptionService


def sync_episodes() -> int:
    episodes = fetch_episodes(settings.podcast_rss_url)
    inserted = 0
    with get_session() as session:
        for ep in episodes:
            exists = session.exec(select(Episode).where(Episode.guid == ep["guid"])).first()
            if exists:
                continue
            session.add(
                Episode(
                    guid=ep["guid"],
                    title=ep["title"],
                    published_at=ep["published_at"],
                    audio_url=ep["audio_url"],
                )
            )
            inserted += 1
        session.commit()
    return inserted


def process_pending_episodes(limit: int = 3) -> int:
    transcriber = TranscriptionService(
        api_key=settings.openai_api_key,
        model=settings.openai_transcription_model,
    )
    summarizer = SummarizationService(
        api_key=settings.openai_api_key,
        model=settings.openai_summary_model,
    )

    processed = 0
    with get_session() as session:
        pending = session.exec(
            select(Episode).where(Episode.transcript_status == "pending").limit(limit)
        ).all()

        for ep in pending:
            transcript = transcriber.transcribe(ep.audio_url)
            summary = summarizer.summarize(transcript)

            ep.transcript_text = transcript or None
            ep.transcript_status = "done" if transcript else "missing"

            session.add(
                Insight(
                    episode_id=ep.id,
                    summary=summary["summary"],
                    key_takeaways=summary["key_takeaways"],
                    market_themes=summary["market_themes"],
                    risk_flags=summary["risk_flags"],
                )
            )
            session.add(ep)
            processed += 1

        session.commit()
    return processed
