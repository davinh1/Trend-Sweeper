from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

from apps.api.app.models.entities import Template, Trend


def health_summary(db: Session) -> dict:
    db.execute(text("SELECT 1"))
    templates = db.query(Template).count()
    trends = db.query(Trend).count()
    return {
        "api": "ok",
        "database": "ok",
        "templates": templates,
        "trends": trends,
        "timestamp": datetime.now(timezone.utc),
    }
