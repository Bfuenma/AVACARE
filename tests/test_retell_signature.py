from app.schemas import Provider, SignatureStatus
from app.security import provider_hmac, verify_provider_signature


def test_retell_signature(settings):
    body = b'{"event_id":"retell-1"}'
    sig = provider_hmac(settings.retell_webhook_secret, body)
    assert verify_provider_signature(Provider.RETELL, settings, body=body, signature=sig) == SignatureStatus.VALID
    assert verify_provider_signature(Provider.RETELL, settings, body=body, signature="bad") == SignatureStatus.INVALID
