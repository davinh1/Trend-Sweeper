from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy.orm import Session

from apps.api.app.models.entities import Post, Trend, TrendSnapshot
from services.trend_engine.src.clustering import cluster_posts
from services.trend_engine.src.scoring import score_cluster


def recompute_trends(db: Session) -> list[Trend]:
    posts = db.query(Post).filter(Post.enrichment_status == "ready").all()
    clusters = cluster_posts(posts)
    updated: list[Trend] = []
    for cluster_key, clustered_posts in clusters.items():
        scores = score_cluster(clustered_posts)
        first_seen = min(post.created_at_source for post in clustered_posts)
        last_seen = max(post.created_at_source for post in clustered_posts)
        trend = (
            db.query(Trend)
            .filter(Trend.title == cluster_key.replace("#", "").title())
            .one_or_none()
        )
        explanation = {
            "why_ranked": {
                "velocity": scores["velocity"],
                "platforms": sorted({post.source_platform for post in clustered_posts}),
                "creators": len({post.author_external_id for post in clustered_posts}),
            },
            "template_seed": scores["template_parameters_seed"],
        }
        if not trend:
            trend = Trend(
                title=cluster_key.replace("#", "").title(),
                status="candidate",
                locale=clustered_posts[0].locale,
                first_seen_at=first_seen,
                last_seen_at=last_seen,
                score_total=scores["total"],
                score_velocity=scores["velocity"],
                score_acceleration=scores["acceleration"],
                score_persistence=scores["persistence"],
                score_cross_platform=scores["cross_platform"],
                score_creator_dispersion=scores["creator_dispersion"],
                score_remixability=scores["remixability"],
                score_ar_suitability=scores["ar_suitability"],
                explanation_json=explanation,
                canonical_keywords=[cluster_key],
                canonical_hashtags=list({tag for post in clustered_posts for tag in post.hashtags}),
                representative_post_ids=[post.id for post in clustered_posts[:5]],
                selected_template=scores["recommended_template"],
            )
            db.add(trend)
            db.flush()
        else:
            trend.last_seen_at = last_seen
            trend.score_total = scores["total"]
            trend.score_velocity = scores["velocity"]
            trend.score_acceleration = scores["acceleration"]
            trend.score_persistence = scores["persistence"]
            trend.score_cross_platform = scores["cross_platform"]
            trend.score_creator_dispersion = scores["creator_dispersion"]
            trend.score_remixability = scores["remixability"]
            trend.score_ar_suitability = scores["ar_suitability"]
            trend.explanation_json = explanation
            trend.canonical_hashtags = list({tag for post in clustered_posts for tag in post.hashtags})
            trend.representative_post_ids = [post.id for post in clustered_posts[:5]]
            trend.selected_template = scores["recommended_template"]
        db.add(
            TrendSnapshot(
                trend_id=trend.id,
                snapshot_time=datetime.now(timezone.utc),
                volume=len(clustered_posts),
                engagement_sum=sum(
                    post.like_count + post.comment_count + post.share_count + post.view_count
                    for post in clustered_posts
                ),
                growth_rate=scores["velocity"],
                evidence_json={
                    "sample_posts": [post.text[:120] for post in clustered_posts[:3]],
                    "template": scores["recommended_template"],
                },
            )
        )
        updated.append(trend)
    db.commit()
    return updated
