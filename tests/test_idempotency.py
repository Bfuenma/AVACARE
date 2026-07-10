import pytest

from app.models import User
from app.schemas import Channel, InternalEvent, Provider, SignatureStatus
from app.services.sessions import DuplicateEvent, SessionService


def test_webhook_retries_do_not_duplicate_events(db_session, settings):
    user = db_session.query(User).filter_by(display_name="Jordan Rivera").one()
    service = SessionService(settings)
    event = InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.SMS,
        provider_event_id="SMRETRY",
        correlation_id="retry-1",
        from_identifier="+15615550123",
        user_text="finance",
    )
    session = service.get_or_create_active_session(db_session, user=user, event=event)

    service.record_event(db_session, session=session, event=event, signature_status=SignatureStatus.VALID)
    with pytest.raises(DuplicateEvent):
        service.record_event(db_session, session=session, event=event, signature_status=SignatureStatus.VALID)
