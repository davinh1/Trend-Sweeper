from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from apps.api.app.db.session import get_db
from apps.api.app.schemas.trends import AnalyticsEventRequest
from apps.api.app.services.trend_service import record_analytics_event

router = APIRouter(prefix="/analytics")


@router.post("/events", status_code=status.HTTP_202_ACCEPTED)
def analytics_event(payload: AnalyticsEventRequest, db: Session = Depends(get_db)) -> dict:
    event = record_analytics_event(db, payload.model_dump())
    return {"accepted": True, "id": event.id}
