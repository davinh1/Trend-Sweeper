from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from apps.api.app.models.entities import (
    AnalyticsEvent,
    ModerationAction,
    Template,
    Trend,
    TrendPack,
    TrendSnapshot,
)
from services.creative_pipeline.src.pipeline import create_trend_pack


def list_trends(db: Session, status: Optional[str] = None) -> tuple[list[Trend], int]:
    query = select(Trend).order_by(desc(Trend.score_total))
    if status:
        query = query.where(Trend.status == status)
    items = list(db.scalars(query))
    return items, len(items)


def get_trend(db: Session, trend_id: str) -> Optional[Trend]:
    return db.get(Trend, trend_id)


def get_snapshots(db: Session, trend_id: str) -> list[TrendSnapshot]:
    return list(
        db.scalars(
            select(TrendSnapshot).where(TrendSnapshot.trend_id == trend_id).order_by(desc(TrendSnapshot.snapshot_time))
        )
    )


def list_templates(db: Session) -> list[Template]:
    return list(db.scalars(select(Template).order_by(Template.name)))


def approve_trend(db: Session, trend: Trend, reviewer_id: str, notes: str) -> TrendPack:
    trend.status = "approved"
    db.add(
        ModerationAction(
            trend_id=trend.id,
            reviewer_id=reviewer_id,
            action="approve",
            notes=notes,
        )
    )
    trend_pack = create_trend_pack(db=db, trend=trend, publish=True)
    db.commit()
    db.refresh(trend_pack)
    return trend_pack


def reject_trend(db: Session, trend: Trend, reviewer_id: str, notes: str) -> Trend:
    trend.status = "rejected"
    db.add(
        ModerationAction(
            trend_id=trend.id,
            reviewer_id=reviewer_id,
            action="reject",
            notes=notes,
        )
    )
    db.commit()
    db.refresh(trend)
    return trend


def current_trend_pack(db: Session, locale: str) -> Optional[TrendPack]:
    return db.scalar(
        select(TrendPack)
        .where(TrendPack.status == "published")
        .order_by(desc(TrendPack.published_at))
    )


def get_trend_pack(db: Session, trend_pack_id: str) -> Optional[TrendPack]:
    return db.get(TrendPack, trend_pack_id)


def record_analytics_event(db: Session, payload: dict) -> AnalyticsEvent:
    event = AnalyticsEvent(timestamp=datetime.now(timezone.utc), **payload)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event
