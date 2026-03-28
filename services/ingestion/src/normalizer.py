from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4
from typing import Optional

from trendlens_shared.schemas import CanonicalPost

from services.ingestion.src.models import SourcePost


def normalize_source_post(post: SourcePost, raw_payload_url: Optional[str] = None) -> CanonicalPost:
    return CanonicalPost(
        id=str(uuid4()),
        source_platform=post.platform,  # type: ignore[arg-type]
        external_post_id=post.external_id,
        author_external_id=post.author_id,
        author_handle=post.author_handle,
        text=post.text,
        language="en",
        created_at_source=post.created_at,
        ingested_at=datetime.now(timezone.utc),
        like_count=post.metrics.get("likes", 0),
        comment_count=post.metrics.get("comments", 0),
        share_count=post.metrics.get("shares", 0),
        view_count=post.metrics.get("views", 0),
        hashtags=post.hashtags,
        mentions=post.mentions,
        media_type=post.media_type,  # type: ignore[arg-type]
        media_urls=post.media_urls,
        thumbnail_url=post.thumbnail_url,
        raw_payload_url=raw_payload_url,
        locale=post.locale,
    )
