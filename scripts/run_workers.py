from apps.api.app.db.session import SessionLocal
from services.enrichment.src.pipeline import enrich_ready_posts
from services.trend_engine.src.pipeline import recompute_trends


def main() -> None:
    db = SessionLocal()
    try:
        enriched = enrich_ready_posts(db)
        trends = recompute_trends(db)
        print(f"workers processed enriched={enriched} trends={len(trends)}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
