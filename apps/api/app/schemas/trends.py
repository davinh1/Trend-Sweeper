from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class TrendResponse(BaseModel):
    id: str
    title: str
    status: str
    locale: Optional[str] = None
    first_seen_at: datetime
    last_seen_at: datetime
    score_total: float
    score_velocity: float
    score_acceleration: float
    score_persistence: float
    score_cross_platform: float
    score_creator_dispersion: float
    score_remixability: float
    score_ar_suitability: float
    explanation_json: dict[str, Any]
    canonical_keywords: list[str]
    canonical_hashtags: list[str]
    representative_post_ids: list[str]
    selected_template: Optional[str] = None

    model_config = {"from_attributes": True}


class TrendListResponse(BaseModel):
    items: list[TrendResponse]
    total: int


class ModerationRequest(BaseModel):
    reviewer_id: str = "system-admin"
    notes: str = ""


class TemplateResponse(BaseModel):
    id: str
    name: str
    template_class: str
    description: str
    config_schema: dict[str, Any]
    preview_asset_url: Optional[str] = None

    model_config = {"from_attributes": True}


class TrendPackResponse(BaseModel):
    id: str
    trend_id: str
    template_id: str
    version: int
    runtime_config_json: dict[str, Any]
    asset_manifest_json: dict[str, Any]
    status: str
    published_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class GenerateAssetRequest(BaseModel):
    trend_id: str
    template_id: Optional[str] = None
    locale: str = "en-US"
    publish: bool = False


class AnalyticsEventRequest(BaseModel):
    event_type: str
    trend_pack_id: Optional[str] = None
    template_id: Optional[str] = None
    locale: Optional[str] = None
    platform: str
    session_id: Optional[str] = None
    properties: dict[str, Any] = Field(default_factory=dict)


class HealthResponse(BaseModel):
    api: str
    database: str
    templates: int
    trends: int
    timestamp: datetime
