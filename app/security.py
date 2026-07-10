from __future__ import annotations

import base64
import hashlib
import hmac
from urllib.parse import urlencode

from app.schemas import Provider, SignatureStatus
from app.settings import Settings


def sha256_hexdigest(value: bytes | str) -> str:
    if isinstance(value, str):
        value = value.encode()
    return hashlib.sha256(value).hexdigest()


def constant_time_compare(left: str, right: str) -> bool:
    return hmac.compare_digest(left.encode(), right.encode())


def verify_twilio_signature(
    *, url: str, form: dict[str, str], signature: str | None, auth_token: str
) -> SignatureStatus:
    if not signature:
        return SignatureStatus.INVALID
    payload = url + "".join(f"{key}{form[key]}" for key in sorted(form))
    expected = base64.b64encode(
        hmac.new(auth_token.encode(), payload.encode(), hashlib.sha1).digest()
    ).decode()
    return SignatureStatus.VALID if constant_time_compare(expected, signature) else SignatureStatus.INVALID


def provider_hmac(secret: str, body: bytes) -> str:
    return hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()


def verify_shared_hmac(secret: str, body: bytes, signature: str | None) -> SignatureStatus:
    if not signature:
        return SignatureStatus.INVALID
    expected = provider_hmac(secret, body)
    normalized = signature.removeprefix("sha256=").strip()
    return SignatureStatus.VALID if constant_time_compare(expected, normalized) else SignatureStatus.INVALID


def verify_provider_signature(
    provider: Provider,
    settings: Settings,
    *,
    body: bytes,
    url: str = "",
    form: dict[str, str] | None = None,
    signature: str | None = None,
) -> SignatureStatus:
    if provider == Provider.TWILIO:
        return verify_twilio_signature(
            url=url, form=form or {}, signature=signature, auth_token=settings.twilio_auth_token
        )
    if provider == Provider.VAPI:
        return verify_shared_hmac(settings.vapi_webhook_secret, body, signature)
    if provider == Provider.RETELL:
        return verify_shared_hmac(settings.retell_webhook_secret, body, signature)
    if provider == Provider.BLUEBUBBLES:
        return verify_shared_hmac(settings.bluebubbles_webhook_secret, body, signature)
    return SignatureStatus.UNSUPPORTED


def twilio_test_signature(url: str, form: dict[str, str], auth_token: str) -> str:
    payload = url + "".join(f"{key}{form[key]}" for key in sorted(form))
    return base64.b64encode(hmac.new(auth_token.encode(), payload.encode(), hashlib.sha1).digest()).decode()


def canonical_query(params: dict[str, str]) -> str:
    return urlencode(sorted(params.items()))
