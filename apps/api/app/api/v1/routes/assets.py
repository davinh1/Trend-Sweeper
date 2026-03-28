from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from apps.api.app.api.deps import require_admin
from apps.api.app.db.session import get_db
from apps.api.app.models.entities import User
from apps.api.app.schemas.trends import GenerateAssetRequest
from apps.api.app.services.trend_service import get_trend
from services.creative_pipeline.src.pipeline import create_trend_pack

router = APIRouter(prefix="/assets")


@router.post("/generate")
def generate_asset(
    payload: GenerateAssetRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
) -> dict:
    trend = get_trend(db, payload.trend_id)
    if not trend:
        raise HTTPException(status_code=404, detail="Trend not found")
    pack = create_trend_pack(db=db, trend=trend, template_id=payload.template_id, publish=payload.publish)
    db.commit()
    return {"trend_pack_id": pack.id, "status": pack.status}
