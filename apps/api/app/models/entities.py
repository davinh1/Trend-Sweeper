from __future__ import annotations

from datetime import datetime
from typing import Optional
from uuid import uuid4

from sqlalchemy import JSON, Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from apps.api.app.db.base import Base


def _uuid() -> str:
    return str(uuid4())


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String, default="admin")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    source_platform: Mapped[str] = mapped_column(String, index=True)
    external_post_id: Mapped[str] = mapped_column(String, index=True)
    author_external_id: Mapped[str] = mapped_column(String, index=True)
    author_handle: Mapped[str] = mapped_column(String, index=True)
    text: Mapped[str] = mapped_column(Text, default="")
    language: Mapped[str] = mapped_column(String, default="en")
    created_at_source: Mapped[datetime] = mapped_column(DateTime, index=True)
    ingested_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    like_count: Mapped[int] = mapped_column(Integer, default=0)
    comment_count: Mapped[int] = mapped_column(Integer, default=0)
    share_count: Mapped[int] = mapped_column(Integer, default=0)
    view_count: Mapped[int] = mapped_column(Integer, default=0)
    save_count: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    hashtags: Mapped[list[str]] = mapped_column(JSON, default=list)
    mentions: Mapped[list[str]] = mapped_column(JSON, default=list)
    audio_external_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    media_type: Mapped[str] = mapped_column(String)
    media_urls: Mapped[list[str]] = mapped_column(JSON, default=list)
    thumbnail_url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    raw_payload_url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    geo: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    locale: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    enrichment_status: Mapped[str] = mapped_column(String, default="pending")

    media_assets: Mapped[list["MediaAsset"]] = relationship(back_populates="post")


class MediaAsset(Base):
    __tablename__ = "media_assets"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    post_id: Mapped[str] = mapped_column(ForeignKey("posts.id"), index=True)
    media_kind: Mapped[str] = mapped_column(String)
    source_url: Mapped[str] = mapped_column(String)
    object_storage_url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    duration: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    width: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    height: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    frame_sample_urls: Mapped[list[str]] = mapped_column(JSON, default=list)
    transcript: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    ocr_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    embedding_ref: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    metadata_json: Mapped[dict] = mapped_column(JSON, default=dict)

    post: Mapped[Post] = relationship(back_populates="media_assets")


class Trend(Base):
    __tablename__ = "trends"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    title: Mapped[str] = mapped_column(String, index=True)
    status: Mapped[str] = mapped_column(String, default="candidate", index=True)
    locale: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime)
    score_total: Mapped[float] = mapped_column(Float, default=0.0)
    score_velocity: Mapped[float] = mapped_column(Float, default=0.0)
    score_acceleration: Mapped[float] = mapped_column(Float, default=0.0)
    score_persistence: Mapped[float] = mapped_column(Float, default=0.0)
    score_cross_platform: Mapped[float] = mapped_column(Float, default=0.0)
    score_creator_dispersion: Mapped[float] = mapped_column(Float, default=0.0)
    score_remixability: Mapped[float] = mapped_column(Float, default=0.0)
    score_ar_suitability: Mapped[float] = mapped_column(Float, default=0.0)
    explanation_json: Mapped[dict] = mapped_column(JSON, default=dict)
    canonical_keywords: Mapped[list[str]] = mapped_column(JSON, default=list)
    canonical_hashtags: Mapped[list[str]] = mapped_column(JSON, default=list)
    representative_post_ids: Mapped[list[str]] = mapped_column(JSON, default=list)
    selected_template: Mapped[Optional[str]] = mapped_column(String, nullable=True)


class TrendSnapshot(Base):
    __tablename__ = "trend_snapshots"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    trend_id: Mapped[str] = mapped_column(ForeignKey("trends.id"), index=True)
    snapshot_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    volume: Mapped[int] = mapped_column(Integer, default=0)
    engagement_sum: Mapped[int] = mapped_column(Integer, default=0)
    growth_rate: Mapped[float] = mapped_column(Float, default=0.0)
    evidence_json: Mapped[dict] = mapped_column(JSON, default=dict)


class ModerationAction(Base):
    __tablename__ = "moderation_actions"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    trend_id: Mapped[str] = mapped_column(ForeignKey("trends.id"), index=True)
    reviewer_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    action: Mapped[str] = mapped_column(String)
    notes: Mapped[str] = mapped_column(Text, default="")
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Template(Base):
    __tablename__ = "templates"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    template_class: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text)
    config_schema: Mapped[dict] = mapped_column(JSON, default=dict)
    preview_asset_url: Mapped[Optional[str]] = mapped_column(String, nullable=True)


class TrendPack(Base):
    __tablename__ = "trend_packs"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    trend_id: Mapped[str] = mapped_column(ForeignKey("trends.id"), index=True)
    template_id: Mapped[str] = mapped_column(ForeignKey("templates.id"))
    version: Mapped[int] = mapped_column(Integer, default=1)
    runtime_config_json: Mapped[dict] = mapped_column(JSON, default=dict)
    asset_manifest_json: Mapped[dict] = mapped_column(JSON, default=dict)
    status: Mapped[str] = mapped_column(String, default="draft")
    published_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)


class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    event_type: Mapped[str] = mapped_column(String, index=True)
    trend_pack_id: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    template_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    locale: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    platform: Mapped[str] = mapped_column(String)
    session_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    properties: Mapped[dict] = mapped_column(JSON, default=dict)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
