from app.models import User
from app.schemas import Channel, Provider
from app.services.verification import VerificationService


def test_whitelist_is_consistent_across_voice_sms_and_imessage(db_session, settings):
    service = VerificationService(settings)

    assert service.is_whitelisted(db_session, "+1 (561) 555-0123", Channel.VOICE)[0] is True
    assert service.is_whitelisted(db_session, "5615550123", Channel.SMS)[0] is True
    assert service.is_whitelisted(db_session, "jordan@example.com", Channel.IMESSAGE)[0] is True
    assert service.is_whitelisted(db_session, "+13135550999", Channel.VOICE)[0] is False


def test_pin_started_on_voice_can_be_confirmed_on_sms(db_session, settings):
    user = db_session.query(User).filter_by(display_name="Jordan Rivera").one()
    user.verification_status = "unverified"
    service = VerificationService(settings)
    pin, row = service.issue_pin(
        db_session,
        user=user,
        channel=Channel.VOICE,
        provider=Provider.TWILIO,
        correlation_id="cross-channel-pin",
    )

    assert service.confirm_pin(
        db_session, user_id=user.id, code=pin, correlation_id=row.correlation_id
    )
    assert user.verification_status == "verified"
