from __future__ import annotations

from sqlalchemy.orm import Session

from app.models import User
from app.schemas import InternalEvent, SignatureStatus, StandardResponse, VerificationStatus
from app.services.audit import audit
from app.services.routing import RoutingService
from app.services.sessions import DuplicateEvent, SessionService
from app.services.verification import VerificationService
from app.settings import Settings


class Orchestrator:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.routing = RoutingService()
        self.sessions = SessionService(settings)
        self.verification = VerificationService(settings)

    def handle_event(
        self, db: Session, *, event: InternalEvent, signature_status: SignatureStatus
    ) -> StandardResponse:
        if signature_status != SignatureStatus.VALID:
            audit(
                db,
                event_type="signature",
                decision="rejected",
                provider=event.provider,
                channel=event.channel,
                details={"signature_status": signature_status.value},
            )
            db.commit()
            return StandardResponse(
                status="denied",
                message="Webhook signature validation failed.",
                verification=VerificationStatus.DENIED,
            )

        whitelisted, user = self.verification.is_whitelisted(
            db, event.from_identifier, event.channel
        )
        if not user:
            audit(
                db,
                event_type="verification",
                decision="no_user",
                provider=event.provider,
                channel=event.channel,
                details={"from_identifier": event.from_identifier},
            )
            db.commit()
            return StandardResponse(
                status="denied",
                message="Caller is not registered with AvaCare.",
                verification=VerificationStatus.DENIED,
            )
        if not whitelisted or user.verification_status != "verified":
            audit(
                db,
                event_type="verification",
                decision="pin_required",
                user_id=user.id,
                provider=event.provider,
                channel=event.channel,
            )
            db.commit()
            return StandardResponse(
                status="denied",
                message="PIN verification is required before routing.",
                verification=VerificationStatus.PIN_REQUIRED,
            )

        session = self.sessions.get_or_create_active_session(db, user=user, event=event)
        session = self.sessions.acquire_lock(
            db,
            session=session,
            owner=event.correlation_id,
            channel=event.channel,
            provider=event.provider,
        )
        try:
            self.sessions.record_event(
                db, session=session, event=event, signature_status=signature_status
            )
        except DuplicateEvent:
            audit(
                db,
                event_type="idempotency",
                decision="duplicate",
                user_id=user.id,
                session_id=session.id,
                provider=event.provider,
                channel=event.channel,
                details={"provider_event_id": event.provider_event_id},
            )
            db.commit()
            return StandardResponse(
                status="duplicate",
                message="Webhook retry ignored; event was already recorded.",
                session_id=session.id,
                verification=VerificationStatus.VERIFIED,
            )

        resolved = self.routing.resolve(event.user_text)
        if resolved.agent:
            session.selected_agent = resolved.agent.value

        audit(
            db,
            event_type="routing",
            decision=resolved.method,
            user_id=user.id,
            session_id=session.id,
            provider=event.provider,
            channel=event.channel,
            details={"matched": resolved.matched, "agent": resolved.agent.value if resolved.agent else None},
        )
        db.commit()
        return StandardResponse(
            status="accepted",
            message=resolved.message,
            session_id=session.id,
            agent=resolved.agent,
            verification=VerificationStatus.VERIFIED,
        )


def seed_demo_user(db: Session) -> User:
    from app.models import AllowedCaller, UserProfile

    user = User(
        primary_phone="+15615550123",
        imessage_identifier="jordan@example.com",
        email="jordan@example.com",
        display_name="Jordan Rivera",
        whitelist_status="allowed",
        verification_status="verified",
    )
    db.add(user)
    db.flush()
    db.add(UserProfile(user_id=user.id, shared_profile={"plan": "All Access"}))
    db.add(
        AllowedCaller(
            user_id=user.id,
            identifier="5615550123",
            channel="voice",
            relationship="self",
            active=True,
        )
    )
    db.add(
        AllowedCaller(
            user_id=user.id,
            identifier="5615550123",
            channel="sms",
            relationship="self",
            active=True,
        )
    )
    db.add(
        AllowedCaller(
            user_id=user.id,
            identifier="jordan@example.com",
            channel="imessage",
            relationship="self",
            active=True,
        )
    )
    db.flush()
    return user
