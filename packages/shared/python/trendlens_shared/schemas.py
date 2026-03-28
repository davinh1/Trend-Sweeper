from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Optional

from pydantic import BaseModel, Field


class CanonicalPost(BaseModel):
    id: str
    source_platform: Literal["youtube", "twitter", "instagram", "tiktok", "mock"]
    external_post_id: str
    author_external_id: str
    author_handle: str
    text: str
    language: str = "en"
    created_at_source: datetime
    ingested_at: datetime
    like_count: int = 0
    comment_count: int = 0
    share_count: int = 0
    view_count: int = 0
    save_count: Optional[int] = None
    hashtags: list[str] = Field(default_factory=list)
    mentions: list[str] = Field(default_factory=list)
    audio_external_id: Optional[str] = None
    media_type: Literal["video", "image", "text", "mixed"]
    media_urls: list[str] = Field(default_factory=list)
    thumbnail_url: Optional[str] = None
    raw_payload_url: Optional[str] = None
    geo: Optional[str] = None
    locale: Optional[str] = None


class Trend(BaseModel):
    id: str
    title: str
    status: Literal["candidate", "approved", "rejected", "published"]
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
    explanation_json: dict[str, Any] = Field(default_factory=dict)
    canonical_keywords: list[str] = Field(default_factory=list)
    canonical_hashtags: list[str] = Field(default_factory=list)
    representative_post_ids: list[str] = Field(default_factory=list)
    selected_template: Optional[str] = None


class TrendSnapshot(BaseModel):
    id: str
    trend_id: str
    snapshot_time: datetime
    volume: int
    engagement_sum: int
    growth_rate: float
    evidence_json: dict[str, Any] = Field(default_factory=dict)


class TrendPack(BaseModel):
    id: str
    trend_id: str
    template_id: str
    version: int = 1
    runtime_config_json: dict[str, Any] = Field(default_factory=dict)
    asset_manifest_json: dict[str, Any] = Field(default_factory=dict)
    status: Literal["draft", "published", "archived"]
    published_at: Optional[datetime] = None


class ModerationAction(BaseModel):
    id: str
    trend_id: str
    reviewer_id: str
    action: Literal["approve", "reject"]
    notes: str = ""
    timestamp: datetime


class AnalyticsEvent(BaseModel):
    event_type: str
    trend_pack_id: Optional[str] = None
    template_id: Optional[str] = None
    locale: Optional[str] = None
    platform: Literal["lens_studio", "camera_kit", "admin_web", "api"]
    session_id: Optional[str] = None
    properties: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime
