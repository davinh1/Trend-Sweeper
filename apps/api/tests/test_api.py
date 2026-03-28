from datetime import datetime

from fastapi.testclient import TestClient

from apps.api.app.db.base import Base
from apps.api.app.db.session import engine
from apps.api.app.main import app
from apps.api.app.models.entities import Template, Trend


def setup_module() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with engine.begin() as connection:
        connection.execute(
            Template.__table__.insert(),
            [
                {
                    "id": "text-overlay",
                    "name": "Text Overlay",
                    "template_class": "text_overlay",
                    "description": "Caption-forward template",
                    "config_schema": {"fields": ["headline", "palette"]},
                    "preview_asset_url": None,
                }
            ],
        )
        connection.execute(
            Trend.__table__.insert(),
            [
                {
                    "id": "trend-1",
                    "title": "Mock trend",
                    "status": "candidate",
                    "locale": "en-US",
                    "first_seen_at": datetime.utcnow(),
                    "last_seen_at": datetime.utcnow(),
                    "score_total": 72.3,
                    "score_velocity": 0.8,
                    "score_acceleration": 0.6,
                    "score_persistence": 0.5,
                    "score_cross_platform": 0.4,
                    "score_creator_dispersion": 0.7,
                    "score_remixability": 0.8,
                    "score_ar_suitability": 0.9,
                    "explanation_json": {"reason": "fixture"},
                    "canonical_keywords": ["mock"],
                    "canonical_hashtags": ["#mock"],
                    "representative_post_ids": ["post-1"],
                    "selected_template": "text-overlay",
                }
            ],
        )


client = TestClient(app)


def test_list_trends() -> None:
    response = client.get("/api/v1/trends")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] >= 1


def test_approve_trend() -> None:
    login = client.post(
        "/api/v1/auth/login",
        json={"email": "admin@trendlens.example.com", "password": "changeme123"},
    )
    token = login.json()["access_token"]
    response = client.post(
        "/api/v1/trends/trend-1/approve",
        json={"notes": "Looks safe"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "approved"
