from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.orm import Session

from apps.api.app.models.entities import MediaAsset, Post
from services.ingestion.src.connectors.base import BaseConnector
from services.ingestion.src.normalizer import normalize_source_post


@dataclass
class IngestionResult:
    connector: str
    stored_posts: int


def ingest_batch(db: Session, connector: BaseConnector, query: str, limit: int = 25) -> IngestionResult:
    batch = connector.fetch(query=query, limit=limit)
    for item in batch.posts:
        canonical = normalize_source_post(item, raw_payload_url=f"s3://raw/{connector.connector_name}/{item.external_id}.json")
        post = Post(**canonical.model_dump())
        db.add(post)
        for media_url in canonical.media_urls:
            db.add(
                MediaAsset(
                    post=post,
                    media_kind=canonical.media_type,
                    source_url=media_url,
                    object_storage_url=media_url,
                    metadata_json={"connector": connector.connector_name},
                )
            )
    db.commit()
    return IngestionResult(connector=connector.connector_name, stored_posts=len(batch.posts))
