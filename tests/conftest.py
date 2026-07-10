from __future__ import annotations

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.services.orchestrator import seed_demo_user
from app.settings import Settings


@pytest.fixture()
def settings() -> Settings:
    return Settings(
        database_url="sqlite:///:memory:",
        twilio_auth_token="test-token",
        vapi_webhook_secret="vapi-secret",
        retell_webhook_secret="retell-secret",
        bluebubbles_webhook_secret="blue-secret",
        pin_ttl_seconds=600,
        pin_max_attempts=3,
    )


@pytest.fixture()
def db_session():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
    with SessionLocal() as db:
        seed_demo_user(db)
        db.commit()
        yield db
