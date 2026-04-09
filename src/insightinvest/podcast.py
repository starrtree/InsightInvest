from __future__ import annotations

from datetime import datetime, timezone

import feedparser
from dateutil import parser


class PodcastEpisodeDTO(dict):
    """Simple dictionary-like DTO for parsed episodes."""


def fetch_episodes(rss_url: str) -> list[PodcastEpisodeDTO]:
    feed = feedparser.parse(rss_url)
    episodes: list[PodcastEpisodeDTO] = []
    for entry in feed.entries:
        enclosures = entry.get("enclosures", [])
        if not enclosures:
            continue
        audio_url = enclosures[0].get("href")
        if not audio_url:
            continue

        published_raw = entry.get("published") or entry.get("updated")
        published_at = (
            parser.parse(published_raw).astimezone(timezone.utc)
            if published_raw
            else datetime.now(tz=timezone.utc)
        )

        episodes.append(
            PodcastEpisodeDTO(
                guid=entry.get("id") or audio_url,
                title=entry.get("title", "Untitled Episode"),
                published_at=published_at,
                audio_url=audio_url,
            )
        )
    return episodes
