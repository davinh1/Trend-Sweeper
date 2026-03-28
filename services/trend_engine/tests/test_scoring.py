from datetime import datetime

from apps.api.app.models.entities import Post
from services.trend_engine.src.scoring import ar_suitability, score_cluster


def _post(idx: int, platform: str = "youtube") -> Post:
    return Post(
        source_platform=platform,
        external_post_id=f"p-{idx}",
        author_external_id=f"author-{idx}",
        author_handle=f"author_{idx}",
        text="caption remix audio face glow trend",
        created_at_source=datetime.utcnow(),
        like_count=200 + idx,
        comment_count=10,
        share_count=20,
        view_count=1000,
        hashtags=["glowup"],
        media_type="video",
        media_urls=["https://example.com/video.mp4"],
    )


def test_ar_suitability() -> None:
    score, template, seed = ar_suitability(["caption remix audio face glow trend"], ["glowup"])
    assert score > 0
    assert template in {"text-overlay", "face-accessory", "tap-reveal"}
    assert "features" in seed


def test_score_cluster() -> None:
    posts = [_post(1, "youtube"), _post(2, "twitter")]
    scores = score_cluster(posts)
    assert scores["total"] > 0
    assert scores["cross_platform"] > 0
