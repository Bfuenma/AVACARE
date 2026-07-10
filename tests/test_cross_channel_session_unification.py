from app.models import User
from app.schemas import Channel, InternalEvent, Provider, SignatureStatus
from app.services.orchestrator import Orchestrator


def test_sms_and_voice_share_profile_state_and_session(db_session, settings):
    user = db_session.query(User).filter_by(display_name="Jordan Rivera").one()
    orchestrator = Orchestrator(settings)

    voice = InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.VOICE,
        provider_event_id="CALL42",
        correlation_id="call-42",
        from_identifier="+15615550123",
        user_text="my car was hit",
    )
    sms = InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.SMS,
        provider_event_id="SMS42",
        correlation_id="sms-42",
        from_identifier="+15615550123",
        user_text="legal lease question",
    )

    first = orchestrator.handle_event(db_session, event=voice, signature_status=SignatureStatus.VALID)
    second = orchestrator.handle_event(db_session, event=sms, signature_status=SignatureStatus.VALID)

    assert first.status == "accepted"
    assert second.status == "accepted"
    assert first.session_id == second.session_id
    assert user.profile.shared_profile["plan"] == "All Access"
