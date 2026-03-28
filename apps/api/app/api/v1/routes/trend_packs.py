from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from apps.api.app.db.session import get_db
from apps.api.app.schemas.trends import TrendPackResponse
from apps.api.app.services.trend_service import current_trend_pack, get_trend_pack

router = APIRouter(prefix="/trend-packs")


@router.get("/current", response_model=TrendPackResponse)
def get_current_trend_pack(locale: str = "en-US", db: Session = Depends(get_db)) -> TrendPackResponse:
    trend_pack = current_trend_pack(db, locale)
    if not trend_pack:
        raise HTTPException(status_code=404, detail="No published trend pack")
    return TrendPackResponse.model_validate(trend_pack)


@router.get("/{trend_pack_id}", response_model=TrendPackResponse)
def get_pack(trend_pack_id: str, db: Session = Depends(get_db)) -> TrendPackResponse:
    trend_pack = get_trend_pack(db, trend_pack_id)
    if not trend_pack:
        raise HTTPException(status_code=404, detail="Trend pack not found")
    return TrendPackResponse.model_validate(trend_pack)
