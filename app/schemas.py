from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, Field


class Channel(StrEnum):
    VOICE = "voice"
    SMS = "sms"
    IMESSAGE = "imessage"


class Provider(StrEnum):
    TWILIO = "twilio"
    VAPI = "vapi"
    RETELL = "retell"
    BLUEBUBBLES = "bluebubbles"


class AgentPersonality(StrEnum):
    LEGAL = "Legal"
    HEALTH = "Health"
    AUTO = "Auto"
    BUSINESS = "Business"
    FINANCE = "Finance"
    HOME = "Home"
    FAMILY = "Family"
    TRAVEL = "Travel"


class SignatureStatus(StrEnum):
    VALID = "valid"
    INVALID = "invalid"
    UNSUPPORTED = "unsupported"


class VerificationStatus(StrEnum):
    VERIFIED = "verified"
    PIN_REQUIRED = "pin_required"
    DENIED = "denied"


class InternalEvent(BaseModel):
    provider: Provider
    channel: Channel
    provider_event_id: str
    correlation_id: str
    from_identifier: str
    to_identifier: str | None = None
    user_text: str | None = None
    raw_payload: dict[str, Any] = Field(default_factory=dict)
    received_at: datetime = Field(default_factory=datetime.utcnow)


class StandardResponse(BaseModel):
    status: Literal["accepted", "denied", "duplicate", "error"]
    message: str
    session_id: UUID | None = None
    agent: AgentPersonality | None = None
    verification: VerificationStatus | None = None


class VerificationStartRequest(BaseModel):
    channel: Channel
    provider: Provider
    destination: str


class VerificationStartResponse(BaseModel):
    status: str
    expires_at: datetime
    correlation_id: str


class VerificationConfirmRequest(BaseModel):
    code: str = Field(min_length=6, max_length=6)
    channel: Channel
    provider: Provider
    correlation_id: str


class RoutingResolveRequest(BaseModel):
    text: str
    keypad_digit: str | None = None


class RoutingResolveResponse(BaseModel):
    matched: bool
    agent: AgentPersonality | None = None
    method: Literal["keyword", "keypad", "fallback"]
    message: str


class LockRequest(BaseModel):
    owner: str
    channel: Channel
    provider: Provider


class UserProfilePatch(BaseModel):
    display_name: str | None = None
    preferred_channel: Channel | None = None
    metadata: dict[str, Any] | None = None
