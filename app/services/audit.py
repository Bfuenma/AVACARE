from __future__ import annotations

from sqlalchemy.orm import Session

from app.models import AuditLog
from app.schemas import Channel, Provider


def audit(
    db: Session,
    *,
    event_type: str,
    decision: str,
    user_id: str | None = None,
    session_id: str | None = None,
    provider: Provider | str | None = None,
    channel: Channel | str | None = None,
    details: dict | None = None,
) -> AuditLog:
    row = AuditLog(
        user_id=user_id,
        session_id=session_id,
        event_type=event_type,
        provider=str(provider) if provider else None,
        channel=str(channel) if channel else None,
        decision=decision,
        details=details or {},
    )
    db.add(row)
    db.flush()
    return row
