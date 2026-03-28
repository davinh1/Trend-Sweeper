from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4
from typing import Optional

from sqlalchemy.orm import Session

from apps.api.app.models.entities import Template, Trend, TrendPack
from services.creative_pipeline.src.templates import TEMPLATE_LIBRARY


def _default_runtime_config(trend: Trend, template_id: str) -> dict:
    keywords = trend.canonical_keywords or [trend.title.lower()]
    palette = ["#0F172A", "#F97316", "#FDBA74"]
    return {
        "trendId": trend.id,
        "title": trend.title,
        "summary": f"{trend.title} is accelerating across creators and ready for AR deployment.",
        "locale": trend.locale or "en-US",
        "canonicalPhrase": keywords[0],
        "hashtags": trend.canonical_hashtags[:6],
        "palette": palette,
        "typography": {
            "fontFamily": "Space Grotesk",
            "style": "bold_capsule",
            "tracking": 0.04,
        },
        "visualMotifs": trend.explanation_json.get("template_seed", {}).get("features", {}),
        "audioHook": {"label": "Remix-ready hook", "audioExternalId": "stub-audio"},
        "safetyLabel": "reviewed-mvp",
        "selectedTemplate": template_id,
        "runtimeParameters": {
            "headline": trend.title,
            "subhead": "Try the trend",
            "promptText": f"Show your {keywords[0]} version",
            "revealText": "Trend unlocked",
            "tapCount": 1,
        },
    }


def _asset_manifest(trend: Trend, template_id: str) -> dict:
    base = f"https://assets.trendlens.local/{trend.id}"
    return {
        "templateId": template_id,
        "assets": [
            {"kind": "badge", "url": f"{base}/badge.png"},
            {"kind": "sticker", "url": f"{base}/sticker.png"},
            {"kind": "config", "url": f"{base}/runtime.json"},
        ],
        "preview": f"{base}/preview.png",
    }


def ensure_templates(db: Session) -> None:
    for template_id, template in TEMPLATE_LIBRARY.items():
        if db.get(Template, template_id):
            continue
        db.add(
            Template(
                id=template_id,
                name=template["name"],
                template_class=template["class"],
                description=f"Reusable {template['class']} template for Snap delivery.",
                config_schema={"params": template["params"]},
                preview_asset_url=f"https://assets.trendlens.local/templates/{template_id}.png",
            )
        )
    db.commit()


def create_trend_pack(
    db: Session,
    trend: Trend,
    template_id: Optional[str] = None,
    publish: bool = False,
) -> TrendPack:
    ensure_templates(db)
    chosen_template = template_id or trend.selected_template or "text-overlay"
    runtime_config = _default_runtime_config(trend, chosen_template)
    pack = TrendPack(
        id=str(uuid4()),
        trend_id=trend.id,
        template_id=chosen_template,
        version=1,
        runtime_config_json=runtime_config,
        asset_manifest_json=_asset_manifest(trend, chosen_template),
        status="published" if publish else "draft",
        published_at=datetime.now(timezone.utc) if publish else None,
    )
    if publish:
        trend.status = "published"
    db.add(pack)
    db.flush()
    return pack
