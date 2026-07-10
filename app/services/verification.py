from __future__ import annotations

import secrets
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import AllowedCaller, User, VerificationCode
from app.schemas import Channel, Provider
from app.security import sha256_hexdigest
from app.settings import Settings


def normalize_identifier(identifier: str) -> str:
    digits = "".join(ch for ch in identifier if ch.isdigit())
    return digits[-10:] if digits else identifier.strip().lower()


class VerificationService:
    def __init__(self, settings: Settings):
        self.settings = settings

    def user_for_identifier(self, db: Session, identifier: str, channel: Channel) -> User | None:
        normalized = normalize_identifier(identifier)
        allowed = db.scalar(
            select(AllowedCaller).where(
                AllowedCaller.identifier == normalized,
                AllowedCaller.channel == channel.value,
                AllowedCaller.active.is_(True),
            )
        )
        if allowed:
            return db.get(User, allowed.user_id)
        if channel == Channel.IMESSAGE:
            return db.scalar(select(User).where(User.imessage_identifier == identifier))
        return db.scalar(select(User).where(User.primary_phone.like(f"%{normalized}")))

    def is_whitelisted(self, db: Session, identifier: str, channel: Channel) -> tuple[bool, User | None]:
        user = self.user_for_identifier(db, identifier, channel)
        if not user:
            return False, None
        return user.whitelist_status == "allowed", user

    def issue_pin(
        self, db: Session, *, user: User, channel: Channel, provider: Provider, correlation_id: str
    ) -> tuple[str, VerificationCode]:
        pin = f"{secrets.randbelow(1_000_000):06d}"
        row = VerificationCode(
            user_id=user.id,
            code_hash=sha256_hexdigest(pin),
            expires_at=datetime.utcnow() + timedelta(seconds=self.settings.pin_ttl_seconds),
            max_attempts=self.settings.pin_max_attempts,
            issued_by=f"{provider.value}:{channel.value}",
            correlation_id=correlation_id,
        )
        db.add(row)
        db.flush()
        return pin, row

    def confirm_pin(self, db: Session, *, user_id: str, code: str, correlation_id: str) -> bool:
        row = db.scalar(
            select(VerificationCode)
            .where(
                VerificationCode.user_id == user_id,
                VerificationCode.correlation_id == correlation_id,
                VerificationCode.consumed_at.is_(None),
            )
            .order_by(VerificationCode.created_at.desc())
        )
        if not row or row.expires_at < datetime.utcnow() or row.attempts >= row.max_attempts:
            return False
        row.attempts += 1
        if row.code_hash != sha256_hexdigest(code):
            db.flush()
            return False
        row.consumed_at = datetime.utcnow()
        user = db.get(User, user_id)
        if user:
            user.verification_status = "verified"
        db.flush()
        return True
