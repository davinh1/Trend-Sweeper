from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from apps.api.app.api.deps import require_admin
from apps.api.app.db.session import get_db
from apps.api.app.schemas.trends import ModerationRequest, TrendListResponse, TrendResponse
from apps.api.app.models.entities import User
from apps.api.app.services.trend_service import approve_trend, get_trend, list_trends, reject_trend

router = APIRouter(prefix="/trends")


@router.get("", response_model=TrendListResponse)
def trends(status: Optional[str] = None, db: Session = Depends(get_db)) -> TrendListResponse:
    items, total = list_trends(db, status)
    return TrendListResponse(items=[TrendResponse.model_validate(item) for item in items], total=total)


@router.get("/{trend_id}", response_model=TrendResponse)
def trend_detail(trend_id: str, db: Session = Depends(get_db)) -> TrendResponse:
    trend = get_trend(db, trend_id)
    if not trend:
        raise HTTPException(status_code=404, detail="Trend not found")
    return TrendResponse.model_validate(trend)


@router.post("/{trend_id}/approve")
def approve(
    trend_id: str,
    payload: ModerationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
) -> dict:
    trend = get_trend(db, trend_id)
    if not trend:
        raise HTTPException(status_code=404, detail="Trend not found")
    trend_pack = approve_trend(db, trend, current_user.id, payload.notes)
    return {"status": "approved", "trend_pack_id": trend_pack.id}


@router.post("/{trend_id}/reject")
def reject(
    trend_id: str,
    payload: ModerationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
) -> dict:
    trend = get_trend(db, trend_id)
    if not trend:
        raise HTTPException(status_code=404, detail="Trend not found")
    reject_trend(db, trend, current_user.id, payload.notes)
    return {"status": "rejected"}
