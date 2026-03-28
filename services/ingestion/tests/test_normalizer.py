from datetime import datetime, timezone

from services.ingestion.src.models import SourcePost
from services.ingestion.src.normalizer import normalize_source_post


def test_normalize_source_post() -> None:
    post = SourcePost(
        platform="youtube",
        external_id="yt-1",
        author_id="creator-1",
        author_handle="creator",
        text="A trend is emerging",
        created_at=datetime.now(timezone.utc),
        metrics={"likes": 100, "comments": 20, "shares": 10, "views": 5000},
        hashtags=["trend"],
        media_type="video",
        media_urls=["https://example.com/video.mp4"],
    )
    normalized = normalize_source_post(post, raw_payload_url="s3://raw/yt-1.json")
    assert normalized.source_platform == "youtube"
    assert normalized.like_count == 100
    assert normalized.raw_payload_url == "s3://raw/yt-1.json"
