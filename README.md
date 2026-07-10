# AVACARE

Unified FastAPI backend for the AvaCare / Fable 5 system.

This repository implements one backend, one data model, one lock system, one routing layer, and one test suite for AI Voice and SMS/iMessage traffic.

## Architecture

- FastAPI app with modular routers:
  - `health`
  - `webhooks`
  - `users`
  - `sessions`
  - `routing`
  - `agents`
  - `admin`
- Provider adapters normalize inbound Vapi, Retell, Twilio, and BlueBubbles payloads into one `InternalEvent`.
- Shared gates for every inbound event:
  1. Signature verification
  2. Caller whitelist lookup
  3. Channel-agnostic 6-digit PIN verification
  4. Per-user active session lock
  5. Idempotency ledger
  6. Agent routing
  7. Audit log
- Approved agent personalities only:
  - Legal
  - Health
  - Auto
  - Business
  - Finance
  - Home
  - Family
  - Travel

The AvaCare landing page from the provided HTML is served from `/`.

## Run locally

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e ".[test]"
uvicorn app.main:app --reload
```

Open:

- App: <http://localhost:8000>
- API docs: <http://localhost:8000/docs>
- Health: <http://localhost:8000/health>

## Required environment variables

```bash
DATABASE_URL=postgresql+psycopg://...
TWILIO_AUTH_TOKEN=
VAPI_WEBHOOK_SECRET=
RETELL_WEBHOOK_SECRET=
BLUEBUBBLES_WEBHOOK_SECRET=
PIN_TTL_SECONDS=600
PIN_MAX_ATTEMPTS=5
SESSION_LOCK_TTL_SECONDS=900
```

For local development, SQLite defaults are used if no env vars are present.

## Recommended endpoints

- `GET /health`
- `POST /webhooks/twilio/sms`
- `POST /webhooks/twilio/voice`
- `POST /webhooks/vapi`
- `POST /webhooks/retell`
- `POST /webhooks/bluebubbles`
- `POST /api/users/{user_id}/verify/start`
- `POST /api/users/{user_id}/verify/confirm`
- `POST /api/sessions/{session_id}/lock`
- `POST /api/sessions/{session_id}/unlock`
- `GET /api/sessions/{session_id}`
- `GET /api/users/{user_id}/profile`
- `PATCH /api/users/{user_id}/profile`
- `GET /api/agents`
- `POST /api/routing/resolve`
- `POST /api/admin/replay-webhook`

## Database migrations

Alembic migration `0001_unified_fable5_schema` creates:

- `users`
- `user_profiles`
- `sessions`
- `session_events`
- `verification_codes`
- `allowed_callers`
- `agent_personalities`
- `webhook_deliveries`
- `audit_logs`

Run:

```bash
alembic upgrade head
```

## Tests

```bash
pytest
```

Included coverage:

- Twilio signatures
- Vapi signatures
- Retell signatures
- BlueBubbles signatures
- Whitelist and cross-channel PIN flow
- Lock contention
- Idempotency
- Cross-channel session unification

## Operational scripts

```bash
python scripts/smoke_test_webhooks.py --base-url http://localhost:8000
python scripts/stress_test_lock_contention.py --base-url http://localhost:8000
python scripts/replay_sample_payloads.py --base-url http://localhost:8000
```
