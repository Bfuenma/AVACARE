from __future__ import annotations

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import Channel, Provider, StandardResponse
from app.security import verify_provider_signature
from app.services.orchestrator import Orchestrator
from app.services.providers import normalize_json_event, normalize_twilio_sms, normalize_twilio_voice
from app.settings import get_settings

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


async def _raw_body(request: Request) -> bytes:
    return await request.body()


def _orchestrator() -> Orchestrator:
    return Orchestrator(get_settings())


@router.post("/twilio/sms", response_model=StandardResponse)
async def twilio_sms(request: Request, db: Session = Depends(get_db)) -> StandardResponse:
    form = {key: value for key, value in (await request.form()).items()}
    body = "&".join(f"{key}={value}" for key, value in form.items()).encode()
    signature = verify_provider_signature(
        Provider.TWILIO,
        get_settings(),
        body=body,
        url=str(request.url),
        form=form,
        signature=request.headers.get("X-Twilio-Signature"),
    )
    return _orchestrator().handle_event(
        db, event=normalize_twilio_sms(form), signature_status=signature
    )


@router.post("/twilio/voice", response_model=StandardResponse)
async def twilio_voice(request: Request, db: Session = Depends(get_db)) -> StandardResponse:
    form = {key: value for key, value in (await request.form()).items()}
    body = "&".join(f"{key}={value}" for key, value in form.items()).encode()
    signature = verify_provider_signature(
        Provider.TWILIO,
        get_settings(),
        body=body,
        url=str(request.url),
        form=form,
        signature=request.headers.get("X-Twilio-Signature"),
    )
    return _orchestrator().handle_event(
        db, event=normalize_twilio_voice(form), signature_status=signature
    )


@router.post("/vapi", response_model=StandardResponse)
async def vapi(request: Request, db: Session = Depends(get_db)) -> StandardResponse:
    body = await _raw_body(request)
    payload = await request.json()
    signature = verify_provider_signature(
        Provider.VAPI, get_settings(), body=body, signature=request.headers.get("X-Vapi-Signature")
    )
    event = normalize_json_event(Provider.VAPI, Channel.VOICE, payload)
    return _orchestrator().handle_event(db, event=event, signature_status=signature)


@router.post("/retell", response_model=StandardResponse)
async def retell(request: Request, db: Session = Depends(get_db)) -> StandardResponse:
    body = await _raw_body(request)
    payload = await request.json()
    signature = verify_provider_signature(
        Provider.RETELL,
        get_settings(),
        body=body,
        signature=request.headers.get("X-Retell-Signature"),
    )
    event = normalize_json_event(Provider.RETELL, Channel.VOICE, payload)
    return _orchestrator().handle_event(db, event=event, signature_status=signature)


@router.post("/bluebubbles", response_model=StandardResponse)
async def bluebubbles(request: Request, db: Session = Depends(get_db)) -> StandardResponse:
    body = await _raw_body(request)
    payload = await request.json()
    signature = verify_provider_signature(
        Provider.BLUEBUBBLES,
        get_settings(),
        body=body,
        signature=request.headers.get("X-BlueBubbles-Signature"),
    )
    event = normalize_json_event(Provider.BLUEBUBBLES, Channel.IMESSAGE, payload)
    return _orchestrator().handle_event(db, event=event, signature_status=signature)
