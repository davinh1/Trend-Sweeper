from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from apps.api.app.db.session import get_db
from apps.api.app.schemas.trends import TemplateResponse
from apps.api.app.services.trend_service import list_templates

router = APIRouter(prefix="/templates")


@router.get("", response_model=list[TemplateResponse])
def templates(db: Session = Depends(get_db)) -> list[TemplateResponse]:
    return [TemplateResponse.model_validate(item) for item in list_templates(db)]
