from __future__ import annotations

from datetime import datetime, timedelta, timezone

from services.ingestion.src.connectors.base import BaseConnector
from services.ingestion.src.models import IngestionBatch, SourcePost


class MockPlatformConnector(BaseConnector):
    connector_name = "mock"
    official_api = False
    enabled_by_default = False

    def fetch(self, query: str, limit: int = 25) -> IngestionBatch:
        now = datetime.now(timezone.utc)
        posts = [
            SourcePost(
                platform="mock",
                external_id=f"mock-{idx}",
                author_id=f"mock-author-{idx % 6}",
                author_handle=f"mocker_{idx % 6}",
                text=f"{query} transition audio trend",
                created_at=now - timedelta(minutes=idx * 12),
                metrics={
                    "likes": 100 + idx * 5,
                    "comments": 20 + idx,
                    "shares": 8 + idx,
                    "views": 2_000 + idx * 50,
                },
                hashtags=["mock", "optional-scrape"],
                media_urls=[f"https://cdn.example.com/mock/{idx}.mp4"],
                raw_payload={"optional_scrape_adapter": True},
                locale="en-US",
            )
            for idx in range(limit)
        ]
        return IngestionBatch(connector=self.connector_name, posts=posts)
