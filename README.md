# InsightInvest

InsightInvest is a beginner-friendly investment intelligence platform that turns podcast episodes into a chronological insight library and portfolio strategy suggestions.

## What this MVP does

1. Pulls episodes from a podcast RSS feed (configured for Monday Market by default).
2. Stores episodes in SQLite.
3. Transcribes new episodes (OpenAI transcription model when `OPENAI_API_KEY` is present).
4. Summarizes each transcript into key takeaways, themes, and risk flags.
5. Exposes an API for:
   - syncing + processing episodes,
   - reading chronological insights,
   - generating investment strategy suggestions from user financial profile.

## Architecture

- `src/insightinvest/podcast.py` – RSS ingestion.
- `src/insightinvest/transcription.py` – audio → transcript.
- `src/insightinvest/summarization.py` – transcript → structured insights.
- `src/insightinvest/pipeline.py` – orchestration for sync/process jobs.
- `src/insightinvest/strategy.py` – beginner strategy engine using basic allocation logic.
- `src/insightinvest/api.py` – FastAPI interface.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python -m insightinvest.cli init
python -m insightinvest.cli sync
python -m insightinvest.cli process --limit 2
uvicorn insightinvest.api:app --reload
```

### Optional environment variables

- `OPENAI_API_KEY` – enables transcription/summarization via OpenAI models.

> Note: Apple Podcasts pages may not provide a direct RSS feed URL. For production, set `podcast_rss_url` in `config.py` to a verified RSS endpoint for the show.

## Next improvements (recommended)

- Add scheduler (hourly sync + post-release processing).
- Add embeddings + vector DB for semantic search across all episode insights.
- Add richer strategy module (goal-based Monte Carlo projections, tax-aware account prioritization).
- Add frontend dashboard (timeline, “what changed this week”, playbook recommendations).
- Integrate additional elite sources (letters, earnings calls, macro briefings).

