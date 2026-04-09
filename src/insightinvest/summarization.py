from __future__ import annotations

import json

from openai import OpenAI


SUMMARY_PROMPT = """
You are an investment research assistant. Summarize transcript into JSON with keys:
summary, key_takeaways (list), market_themes (list), risk_flags (list).
Focus on beginner-friendly but institution-grade insights.
""".strip()


class SummarizationService:
    def __init__(self, api_key: str | None, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def summarize(self, transcript_text: str) -> dict[str, str]:
        if not transcript_text:
            return {
                "summary": "Transcript unavailable. Summary pending.",
                "key_takeaways": "[]",
                "market_themes": "[]",
                "risk_flags": "[]",
            }
        if not self.api_key:
            return {
                "summary": transcript_text[:500],
                "key_takeaways": json.dumps(["Add OPENAI_API_KEY to enable AI summaries."]),
                "market_themes": json.dumps([]),
                "risk_flags": json.dumps(["Summary generated in fallback mode."]),
            }

        client = OpenAI(api_key=self.api_key)
        res = client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": SUMMARY_PROMPT},
                {"role": "user", "content": transcript_text[:200000]},
            ],
            response_format={"type": "json_object"},
        )
        payload = json.loads(res.output_text)
        return {
            "summary": payload.get("summary", ""),
            "key_takeaways": json.dumps(payload.get("key_takeaways", [])),
            "market_themes": json.dumps(payload.get("market_themes", [])),
            "risk_flags": json.dumps(payload.get("risk_flags", [])),
        }
