from app.schemas import Provider, SignatureStatus
from app.security import provider_hmac, verify_provider_signature


def test_bluebubbles_signature(settings):
    body = b'{"event_id":"blue-1"}'
    sig = provider_hmac(settings.bluebubbles_webhook_secret, body)
    assert (
        verify_provider_signature(Provider.BLUEBUBBLES, settings, body=body, signature=f"sha256={sig}")
        == SignatureStatus.VALID
    )
    assert (
        verify_provider_signature(Provider.BLUEBUBBLES, settings, body=body, signature="bad")
        == SignatureStatus.INVALID
    )
