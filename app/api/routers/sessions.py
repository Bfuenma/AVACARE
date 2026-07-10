from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import SessionState
from app.schemas import LockRequest
from app.services.audit import audit
from app.services.sessions import SessionService
from app.settings import get_settings

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


@router.get("/{session_id}")
def get_session(session_id: str, db: Session = Depends(get_db)) -> dict:
    session = db.get(SessionState, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return {
        "id": session.id,
        "user_id": session.user_id,
        "active_lock_owner": session.active_lock_owner,
        "lock_version": session.lock_version,
        "lock_expires_at": session.lock_expires_at,
        "last_channel": session.last_channel,
        "last_provider": session.last_provider,
        "selected_agent": session.selected_agent,
        "state": session.state,
    }


@router.post("/{session_id}/lock")
def lock_session(session_id: str, payload: LockRequest, db: Session = Depends(get_db)) -> dict:
    session = db.get(SessionState, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    service = SessionService(get_settings())
    service.acquire_lock(
        db,
        session=session,
        owner=payload.owner,
        channel=payload.channel,
        provider=payload.provider,
    )
    audit(
        db,
        event_type="lock",
        decision="acquired_or_reused",
        user_id=session.user_id,
        session_id=session.id,
        provider=payload.provider,
        channel=payload.channel,
    )
    db.commit()
    return {"status": "locked", "active_lock_owner": session.active_lock_owner}


@router.post("/{session_id}/unlock")
def unlock_session(session_id: str, payload: LockRequest, db: Session = Depends(get_db)) -> dict:
    session = db.get(SessionState, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    service = SessionService(get_settings())
    ok = service.unlock(db, session=session, owner=payload.owner)
    audit(
        db,
        event_type="lock",
        decision="released" if ok else "owner_mismatch",
        user_id=session.user_id,
        session_id=session.id,
        provider=payload.provider,
        channel=payload.channel,
    )
    db.commit()
    if not ok:
        raise HTTPException(status_code=409, detail="Lock owner mismatch")
    return {"status": "unlocked"}
