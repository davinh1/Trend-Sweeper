from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from apps.api.app.db.session import get_db
from apps.api.app.schemas.trends import HealthResponse
from apps.api.app.services.health_service import health_summary

router = APIRouter(prefix="/system")


@router.get("/health", response_model=HealthResponse)
def health(db: Session = Depends(get_db)) -> HealthResponse:
    return HealthResponse(**health_summary(db))
