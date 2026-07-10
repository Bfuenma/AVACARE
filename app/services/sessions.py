from __future__ import annotations

from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import SessionEvent, SessionState, User
from app.schemas import Channel, InternalEvent, Provider, SignatureStatus
from app.security import sha256_hexdigest
from app.settings import Settings


class DuplicateEvent(Exception):
    pass


class SessionService:
    def __init__(self, settings: Settings):
        self.settings = settings

    def get_or_create_active_session(
        self, db: Session, *, user: User, event: InternalEvent
    ) -> SessionState:
        session = db.scalar(
            select(SessionState)
            .where(SessionState.user_id == user.id)
            .order_by(SessionState.updated_at.desc())
        )
        if not session:
            session = SessionState(user_id=user.id)
            db.add(session)
            db.flush()
        session.last_channel = event.channel.value
        session.last_provider = event.provider.value
        session.last_event_at = event.received_at
        session.updated_at = datetime.utcnow()
        db.flush()
        return session

    def acquire_lock(
        self, db: Session, *, session: SessionState, owner: str, channel: Channel, provider: Provider
    ) -> SessionState:
        now = datetime.utcnow()
        lock_expired = session.lock_expires_at is None or session.lock_expires_at <= now
        if session.active_lock_owner and not lock_expired:
            session.last_channel = channel.value
            session.last_provider = provider.value
            session.last_event_at = now
            session.updated_at = now
            db.flush()
            return session
        session.active_lock_owner = owner
        session.lock_version += 1
        session.lock_expires_at = now + timedelta(seconds=self.settings.session_lock_ttl_seconds)
        session.last_channel = channel.value
        session.last_provider = provider.value
        session.last_event_at = now
        session.updated_at = now
        db.flush()
        return session

    def unlock(self, db: Session, *, session: SessionState, owner: str | None = None) -> bool:
        if owner and session.active_lock_owner != owner:
            return False
        session.active_lock_owner = None
        session.lock_expires_at = None
        session.updated_at = datetime.utcnow()
        db.flush()
        return True

    def record_event(
        self,
        db: Session,
        *,
        session: SessionState,
        event: InternalEvent,
        signature_status: SignatureStatus,
        direction: str = "inbound",
    ) -> SessionEvent:
        row = SessionEvent(
            session_id=session.id,
            provider=event.provider.value,
            channel=event.channel.value,
            direction=direction,
            idempotency_key=event.provider_event_id,
            correlation_id=event.correlation_id,
            signature_status=signature_status.value,
            payload_hash=sha256_hexdigest(repr(sorted(event.raw_payload.items()))),
            payload=event.raw_payload,
        )
        db.add(row)
        try:
            db.flush()
        except IntegrityError as exc:
            db.rollback()
            raise DuplicateEvent from exc
        return row
