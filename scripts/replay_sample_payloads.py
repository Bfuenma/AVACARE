#!/usr/bin/env python3
from __future__ import annotations

import argparse

import httpx


SAMPLES = [
    {"provider": "twilio", "channel": "voice", "from_identifier": "+15615550123", "user_text": "auto accident"},
    {"provider": "twilio", "channel": "sms", "from_identifier": "+15615550123", "user_text": "budget help"},
    {"provider": "bluebubbles", "channel": "imessage", "from_identifier": "jordan@example.com", "user_text": "travel issue"},
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    args = parser.parse_args()
    with httpx.Client(base_url=args.base_url, timeout=10) as client:
        for idx, sample in enumerate(SAMPLES, start=1):
            sample = {
                **sample,
                "provider_event_id": f"sample-{idx}",
                "correlation_id": f"sample-{idx}",
            }
            response = client.post("/api/admin/replay-webhook", json=sample)
            response.raise_for_status()
            print(response.json())


if __name__ == "__main__":
    main()
