from datetime import datetime, timezone

from apps.api.app.db.base import Base
from apps.api.app.db.session import SessionLocal, engine
from apps.api.app.services.auth_service import ensure_default_admin
from services.creative_pipeline.src.pipeline import create_trend_pack, ensure_templates
from services.enrichment.src.pipeline import enrich_ready_posts
from services.ingestion.src.connectors.twitter import TwitterConnector
from services.ingestion.src.connectors.youtube import YouTubeConnector
from services.ingestion.src.pipeline import ingest_batch
from services.trend_engine.src.pipeline import recompute_trends


def main() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        ensure_default_admin(db)
        ensure_templates(db)
        queries = ["glow up challenge", "office desk reveal", "tap to reveal"]
        for query in queries:
            ingest_batch(db, YouTubeConnector(), query=query, limit=8)
            ingest_batch(db, TwitterConnector(), query=query, limit=6)
        enrich_ready_posts(db)
        trends = recompute_trends(db)
        for trend in trends[:3]:
            if trend.selected_template:
                create_trend_pack(db, trend, publish=True)
        db.commit()
        print(f"seeded at {datetime.now(timezone.utc).isoformat()} with {len(trends)} trends")
    finally:
        db.close()


if __name__ == "__main__":
    main()
