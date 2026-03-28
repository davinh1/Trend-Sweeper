from __future__ import annotations

from datetime import datetime, timedelta, timezone

from services.ingestion.src.connectors.base import BaseConnector
from services.ingestion.src.models import IngestionBatch, SourcePost


class YouTubeConnector(BaseConnector):
    connector_name = "youtube"

    def fetch(self, query: str, limit: int = 25) -> IngestionBatch:
        now = datetime.now(timezone.utc)
        posts = [
            SourcePost(
                platform="youtube",
                external_id=f"yt-{idx}",
                author_id=f"creator-{idx % 4}",
                author_handle=f"creator_{idx % 4}",
                text=f"{query} remix challenge short #{query.replace(' ', '')}",
                created_at=now - timedelta(hours=idx),
                metrics={
                    "likes": 800 + idx * 12,
                    "comments": 50 + idx,
                    "shares": 20 + idx,
                    "views": 15_000 + idx * 250,
                },
                hashtags=[query.replace(" ", ""), "trend", "ar"],
                media_urls=[f"https://cdn.example.com/youtube/{idx}.mp4"],
                thumbnail_url=f"https://cdn.example.com/youtube/{idx}.jpg",
                raw_payload={"stub": True, "query": query},
                locale="en-US",
            )
            for idx in range(limit)
        ]
        return IngestionBatch(connector=self.connector_name, posts=posts)
