from __future__ import annotations

from typing import Any

from app.schemas import Channel, InternalEvent, Provider


def _value(payload: dict[str, Any], *keys: str, default: str = "") -> str:
    for key in keys:
        value = payload.get(key)
        if value is not None:
            return str(value)
    return default


def normalize_twilio_sms(payload: dict[str, Any]) -> InternalEvent:
    return InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.SMS,
        provider_event_id=_value(payload, "MessageSid", "SmsSid"),
        correlation_id=_value(payload, "MessageSid", "SmsSid"),
        from_identifier=_value(payload, "From"),
        to_identifier=_value(payload, "To"),
        user_text=_value(payload, "Body"),
        raw_payload=payload,
    )


def normalize_twilio_voice(payload: dict[str, Any]) -> InternalEvent:
    return InternalEvent(
        provider=Provider.TWILIO,
        channel=Channel.VOICE,
        provider_event_id=_value(payload, "CallSid"),
        correlation_id=_value(payload, "CallSid"),
        from_identifier=_value(payload, "From"),
        to_identifier=_value(payload, "To"),
        user_text=_value(payload, "SpeechResult", "Digits", default=""),
        raw_payload=payload,
    )


def normalize_json_event(provider: Provider, channel: Channel, payload: dict[str, Any]) -> InternalEvent:
    caller = _value(payload, "from", "caller", "phone_number", "sender", "source")
    event_id = _value(payload, "event_id", "id", "message_id", "call_id", default=caller)
    text = _value(payload, "text", "message", "transcript", "input", "body")
    return InternalEvent(
        provider=provider,
        channel=channel,
        provider_event_id=event_id,
        correlation_id=_value(payload, "correlation_id", "conversation_id", "session_id", default=event_id),
        from_identifier=caller,
        to_identifier=_value(payload, "to", "recipient", "destination", default=""),
        user_text=text,
        raw_payload=payload,
    )
