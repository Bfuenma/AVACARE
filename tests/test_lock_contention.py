from app.models import User
from app.schemas import Channel, InternalEvent, Provider
from app.services.sessions import SessionService


def test_same_user_reuses_one_active_lock_across_sms_and_voice(db_session, settings):
    user = db_session.query(User).filter_by(display_name="Jordan Rivera").one()
    service = SessionService(settings)

    voice_event = InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.VOICE,
        provider_event_id="call-1",
        correlation_id="voice-owner",
        from_identifier="+15615550123",
        user_text="auto accident",
    )
    sms_event = InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.SMS,
        provider_event_id="sms-1",
        correlation_id="sms-owner",
        from_identifier="+15615550123",
        user_text="legal lease",
    )

    session = service.get_or_create_active_session(db_session, user=user, event=voice_event)
    service.acquire_lock(
        db_session,
        session=session,
        owner=voice_event.correlation_id,
        channel=voice_event.channel,
        provider=voice_event.provider,
    )
    service.acquire_lock(
        db_session,
        session=session,
        owner=sms_event.correlation_id,
        channel=sms_event.channel,
        provider=sms_event.provider,
    )

    assert session.active_lock_owner == "voice-owner"
    assert session.lock_version == 1
    assert session.last_channel == Channel.SMS.value
