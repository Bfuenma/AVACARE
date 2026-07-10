from app.schemas import Provider, SignatureStatus
from app.security import twilio_test_signature, verify_provider_signature


def test_twilio_signature_accepts_valid_sample(settings):
    url = "https://example.com/webhooks/twilio/sms"
    form = {"From": "+15615550123", "Body": "auto accident", "MessageSid": "SM123"}
    signature = twilio_test_signature(url, form, settings.twilio_auth_token)

    assert (
        verify_provider_signature(
            Provider.TWILIO, settings, body=b"", url=url, form=form, signature=signature
        )
        == SignatureStatus.VALID
    )


def test_twilio_signature_rejects_invalid_sample(settings):
    assert (
        verify_provider_signature(
            Provider.TWILIO,
            settings,
            body=b"",
            url="https://example.com/webhooks/twilio/sms",
            form={"From": "+15615550123"},
            signature="bad",
        )
        == SignatureStatus.INVALID
    )
