from apps.api.app.db.base import Base
from apps.api.app.db.session import engine
from services.creative_pipeline.src.pipeline import ensure_templates
from apps.api.app.db.session import SessionLocal


def main() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        ensure_templates(db)
    finally:
        db.close()
    print("database bootstrapped")


if __name__ == "__main__":
    main()
