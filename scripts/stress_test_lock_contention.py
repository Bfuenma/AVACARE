#!/usr/bin/env python3
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor

import httpx


def replay(base_url: str, idx: int) -> dict:
    payload = {
        "provider": "twilio",
        "channel": "sms" if idx % 2 else "voice",
        "provider_event_id": f"stress-{idx}",
        "correlation_id": f"stress-{idx}",
        "from_identifier": "+15615550123",
        "user_text": "auto accident" if idx % 2 else "legal lease",
    }
    response = httpx.post(f"{base_url}/api/admin/replay-webhook", json=payload, timeout=10)
    response.raise_for_status()
    return response.json()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--events", type=int, default=25)
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(lambda i: replay(args.base_url, i), range(args.events)))
    print({"events": len(results), "session_ids": sorted({r.get("session_id") for r in results})})


if __name__ == "__main__":
    main()
