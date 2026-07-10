from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.api.routers import admin, agents, health, routing, sessions, users, webhooks
from app.database import Base, engine
from app.models import AgentPersonalityRecord
from app.agents import AGENT_REGISTRY


def create_app() -> FastAPI:
    app = FastAPI(title="AvaCare Fable 5 Unified Backend", version="0.1.0")
    app.include_router(health.router)
    app.include_router(webhooks.router)
    app.include_router(users.router)
    app.include_router(sessions.router)
    app.include_router(agents.router)
    app.include_router(routing.router)
    app.include_router(admin.router)

    static_dir = Path(__file__).resolve().parent.parent / "static"
    if static_dir.exists():
        app.mount("/static", StaticFiles(directory=static_dir), name="static")

    @app.get("/", response_class=HTMLResponse)
    def landing_page() -> str:
        index = static_dir / "index.html"
        if index.exists():
            return index.read_text(encoding="utf-8")
        return "<h1>AvaCare</h1><p>Unified FastAPI backend is running.</p>"

    @app.on_event("startup")
    def bootstrap() -> None:
        Base.metadata.create_all(bind=engine)
        # Lightweight bootstrap keeps a fresh dev DB usable; Alembic remains the production path.
        from app.database import SessionLocal

        with SessionLocal() as db:
            for definition in AGENT_REGISTRY.values():
                existing = (
                    db.query(AgentPersonalityRecord)
                    .filter(AgentPersonalityRecord.name == definition.personality.value)
                    .first()
                )
                if not existing:
                    db.add(
                        AgentPersonalityRecord(
                            name=definition.personality.value,
                            system_prompt=definition.system_prompt,
                            config={"keypad": definition.keypad, "keywords": list(definition.keywords)},
                        )
                    )
            db.commit()

    return app


app = create_app()
