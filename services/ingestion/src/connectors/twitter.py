from __future__ import annotations

from datetime import datetime, timedelta, timezone

from services.ingestion.src.connectors.base import BaseConnector
from services.ingestion.src.models import IngestionBatch, SourcePost


class TwitterConnector(BaseConnector):
    connector_name = "twitter"

    def fetch(self, query: str, limit: int = 25) -> IngestionBatch:
        now = datetime.now(timezone.utc)
        posts = [
            SourcePost(
                platform="twitter",
                external_id=f"x-{idx}",
                author_id=f"x-user-{idx % 7}",
                author_handle=f"x_creator_{idx % 7}",
                text=f"{query} but make it AR filter energy #{query.split()[0]}",
                created_at=now - timedelta(minutes=idx * 18),
                metrics={
                    "likes": 250 + idx * 8,
                    "comments": 12 + idx,
                    "shares": 40 + idx * 2,
                    "views": 7_000 + idx * 300,
                },
                hashtags=[query.split()[0], "fyp", "lens"],
                media_type="text",
                raw_payload={"stub": True, "query": query},
                locale="en-US",
            )
            for idx in range(limit)
        ]
        return IngestionBatch(connector=self.connector_name, posts=posts)
