from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AuditLog, SessionEvent, WebhookDelivery
from app.schemas import Channel, InternalEvent, Provider, SignatureStatus, StandardResponse
from app.services.orchestrator import Orchestrator
from app.settings import get_settings

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.post("/replay-webhook", response_model=StandardResponse)
def replay_webhook(payload: dict, db: Session = Depends(get_db)) -> StandardResponse:
    provider = Provider(payload.get("provider", Provider.TWILIO.value))
    channel = Channel(payload.get("channel", Channel.SMS.value))
    event = InternalEvent(
        provider=provider,
        channel=channel,
        provider_event_id=payload.get("provider_event_id", "admin-replay"),
        correlation_id=payload.get("correlation_id", "admin-replay"),
        from_identifier=payload.get("from_identifier", ""),
        to_identifier=payload.get("to_identifier", ""),
        user_text=payload.get("user_text", ""),
        raw_payload=payload,
    )
    return Orchestrator(get_settings()).handle_event(
        db, event=event, signature_status=SignatureStatus.VALID
    )


@router.get("/audit-logs")
def audit_logs(db: Session = Depends(get_db)) -> list[dict]:
    return [
        {
            "id": row.id,
            "event_type": row.event_type,
            "decision": row.decision,
            "provider": row.provider,
            "channel": row.channel,
            "details": row.details,
            "created_at": row.created_at,
        }
        for row in db.query(AuditLog).order_by(AuditLog.created_at.desc()).limit(100)
    ]


@router.get("/webhook-deliveries")
def webhook_deliveries(db: Session = Depends(get_db)) -> list[dict]:
    return [
        {
            "id": row.id,
            "provider": row.provider,
            "status": row.status,
            "retries": row.retries,
            "response_code": row.response_code,
        }
        for row in db.query(WebhookDelivery).order_by(WebhookDelivery.created_at.desc()).limit(100)
    ]


@router.get("/session-events")
def session_events(db: Session = Depends(get_db)) -> list[dict]:
    return [
        {
            "id": row.id,
            "session_id": row.session_id,
            "provider": row.provider,
            "channel": row.channel,
            "idempotency_key": row.idempotency_key,
            "signature_status": row.signature_status,
        }
        for row in db.query(SessionEvent).order_by(SessionEvent.created_at.desc()).limit(100)
    ]
