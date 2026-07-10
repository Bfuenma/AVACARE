#!/usr/bin/env python3
from __future__ import annotations

import argparse

import httpx


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    args = parser.parse_args()
    with httpx.Client(base_url=args.base_url, timeout=10) as client:
        health = client.get("/health")
        health.raise_for_status()
        route = client.post("/api/routing/resolve", json={"text": "my car was hit"})
        route.raise_for_status()
        print({"health": health.json(), "routing": route.json()})


if __name__ == "__main__":
    main()
