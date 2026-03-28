from __future__ import annotations

from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from apps.api.app.core.config import settings
from apps.api.app.core.security import create_access_token, get_password_hash, verify_password
from apps.api.app.models.entities import User


def ensure_default_admin(db: Session) -> User:
    existing = db.scalar(select(User).where(User.email == settings.admin_email))
    if existing:
        return existing

    admin = User(
        email=settings.admin_email,
        password_hash=get_password_hash(settings.admin_password),
        role="admin",
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    return admin


def authenticate(db: Session, email: str, password: str) -> Optional[str]:
    user = db.scalar(select(User).where(User.email == email))
    if not user or not verify_password(password, user.password_hash):
        return None
    return create_access_token(user.id)
