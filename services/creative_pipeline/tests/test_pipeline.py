from datetime import datetime

from apps.api.app.db.base import Base
from apps.api.app.db.session import SessionLocal, engine
from apps.api.app.models.entities import Trend
from services.creative_pipeline.src.pipeline import create_trend_pack, ensure_templates


def setup_module() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_create_trend_pack() -> None:
    db = SessionLocal()
    ensure_templates(db)
    trend = Trend(
        title="Glowup",
        status="approved",
        locale="en-US",
        first_seen_at=datetime.utcnow(),
        last_seen_at=datetime.utcnow(),
        score_total=88,
        score_velocity=0.9,
        score_acceleration=0.8,
        score_persistence=0.6,
        score_cross_platform=0.7,
        score_creator_dispersion=0.6,
        score_remixability=0.8,
        score_ar_suitability=0.9,
        explanation_json={"template_seed": {"features": {"face_centric": 1}}},
        canonical_keywords=["glowup"],
        canonical_hashtags=["glowup"],
        representative_post_ids=["post-1"],
        selected_template="face-accessory",
    )
    db.add(trend)
    db.commit()
    db.refresh(trend)
    pack = create_trend_pack(db, trend, publish=True)
    db.commit()
    assert pack.status == "published"
    assert pack.runtime_config_json["selectedTemplate"] == "face-accessory"
    db.close()
