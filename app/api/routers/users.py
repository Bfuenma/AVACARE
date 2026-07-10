from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, UserProfile
from app.schemas import UserProfilePatch, VerificationConfirmRequest, VerificationStartRequest
from app.services.audit import audit
from app.services.verification import VerificationService
from app.settings import get_settings

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/{user_id}/profile")
def get_profile(user_id: str, db: Session = Depends(get_db)) -> dict:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": user.id,
        "display_name": user.display_name,
        "primary_phone": user.primary_phone,
        "imessage_identifier": user.imessage_identifier,
        "email": user.email,
        "whitelist_status": user.whitelist_status,
        "verification_status": user.verification_status,
        "preferred_channel": user.preferred_channel,
        "profile": user.profile.shared_profile if user.profile else {},
    }


@router.patch("/{user_id}/profile")
def patch_profile(
    user_id: str, payload: UserProfilePatch, db: Session = Depends(get_db)
) -> dict[str, str]:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if payload.display_name:
        user.display_name = payload.display_name
    if payload.preferred_channel:
        user.preferred_channel = payload.preferred_channel.value
    if payload.metadata is not None:
        profile = user.profile or UserProfile(user_id=user.id, shared_profile={})
        profile.shared_profile = {**(profile.shared_profile or {}), **payload.metadata}
        db.add(profile)
    audit(db, event_type="profile", decision="updated", user_id=user.id)
    db.commit()
    return {"status": "updated"}


@router.post("/{user_id}/verify/start")
def start_verification(
    user_id: str, payload: VerificationStartRequest, db: Session = Depends(get_db)
) -> dict:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    service = VerificationService(get_settings())
    pin, row = service.issue_pin(
        db,
        user=user,
        channel=payload.channel,
        provider=payload.provider,
        correlation_id=f"verify:{user_id}:{payload.destination}",
    )
    audit(
        db,
        event_type="verification",
        decision="pin_issued",
        user_id=user.id,
        provider=payload.provider,
        channel=payload.channel,
        details={"correlation_id": row.correlation_id},
    )
    db.commit()
    return {"status": "issued", "pin_for_test_delivery": pin, "expires_at": row.expires_at}


@router.post("/{user_id}/verify/confirm")
def confirm_verification(
    user_id: str, payload: VerificationConfirmRequest, db: Session = Depends(get_db)
) -> dict[str, str]:
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    service = VerificationService(get_settings())
    ok = service.confirm_pin(db, user_id=user.id, code=payload.code, correlation_id=payload.correlation_id)
    audit(
        db,
        event_type="verification",
        decision="pin_confirmed" if ok else "pin_rejected",
        user_id=user.id,
        provider=payload.provider,
        channel=payload.channel,
    )
    db.commit()
    if not ok:
        raise HTTPException(status_code=400, detail="Invalid or expired PIN")
    return {"status": "verified"}
