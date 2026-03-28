from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Optional

from pydantic import BaseModel, Field


class SourcePost(BaseModel):
    platform: str
    external_id: str
    author_id: str
    author_handle: str
    text: str
    created_at: datetime
    metrics: dict[str, int] = Field(default_factory=dict)
    hashtags: list[str] = Field(default_factory=list)
    mentions: list[str] = Field(default_factory=list)
    media_type: str = "video"
    media_urls: list[str] = Field(default_factory=list)
    thumbnail_url: Optional[str] = None
    raw_payload: dict[str, Any] = Field(default_factory=dict)
    locale: Optional[str] = None


class IngestionBatch(BaseModel):
    connector: str
    collected_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    posts: list[SourcePost]
