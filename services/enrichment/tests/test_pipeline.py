from datetime import datetime

from apps.api.app.db.base import Base
from apps.api.app.db.session import SessionLocal, engine
from apps.api.app.models.entities import MediaAsset, Post
from services.enrichment.src.pipeline import enrich_post


def setup_module() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_enrich_post() -> None:
    db = SessionLocal()
    post = Post(
        source_platform="youtube",
        external_post_id="yt-1",
        author_external_id="creator-1",
        author_handle="creator",
        text="This #GlowUp clip with @friend is viral",
        created_at_source=datetime.utcnow(),
        media_type="video",
        media_urls=["https://example.com/video.mp4"],
    )
    db.add(post)
    db.flush()
    db.add(MediaAsset(post=post, media_kind="video", source_url="https://example.com/video.mp4"))
    db.commit()
    db.refresh(post)

    enrich_post(db, post)
    assert "GlowUp" in post.hashtags
    assert "friend" in post.mentions
    assert post.enrichment_status == "ready"
    db.close()
