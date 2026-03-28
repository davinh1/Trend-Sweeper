from __future__ import annotations

import math
import re
from hashlib import sha256

from sqlalchemy.orm import Session

from apps.api.app.models.entities import MediaAsset, Post

HASHTAG_RE = re.compile(r"#(\w+)")
MENTION_RE = re.compile(r"@(\w+)")


def _embedding_ref(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()[:16]


def enrich_post(db: Session, post: Post) -> Post:
    hashtags = sorted(set(post.hashtags + HASHTAG_RE.findall(post.text)))
    mentions = sorted(set(post.mentions + MENTION_RE.findall(post.text)))
    post.hashtags = hashtags
    post.mentions = mentions
    post.enrichment_status = "ready"

    for asset in post.media_assets:
        asset.embedding_ref = _embedding_ref(f"{post.text}:{asset.source_url}")
        asset.transcript = post.text if post.media_type == "video" else None
        asset.ocr_text = post.text if post.media_type in {"image", "mixed"} else None
        asset.metadata_json = {
            "embedding_norm": round(math.sqrt(len(post.text) + 1), 3),
            "entities": hashtags[:3],
            "duplicate_key": _embedding_ref(post.text.lower()),
        }

    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def enrich_ready_posts(db: Session) -> int:
    posts = db.query(Post).filter(Post.enrichment_status == "pending").all()
    count = 0
    for post in posts:
        enrich_post(db, post)
        count += 1
    return count
