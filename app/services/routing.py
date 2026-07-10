from __future__ import annotations

from app.agents import AGENT_REGISTRY, FALLBACK_MESSAGE
from app.schemas import AgentPersonality, RoutingResolveResponse


class RoutingService:
    def resolve(self, text: str | None = None, keypad_digit: str | None = None) -> RoutingResolveResponse:
        digit = (keypad_digit or "").strip()
        if digit:
            for definition in AGENT_REGISTRY.values():
                if definition.keypad == digit:
                    return RoutingResolveResponse(
                        matched=True,
                        agent=definition.personality,
                        method="keypad",
                        message=f"Routed to {definition.personality.value}.",
                    )

        normalized = (text or "").lower()
        for definition in AGENT_REGISTRY.values():
            if any(keyword in normalized for keyword in definition.keywords):
                return RoutingResolveResponse(
                    matched=True,
                    agent=definition.personality,
                    method="keyword",
                    message=f"Routed to {definition.personality.value}.",
                )

        return RoutingResolveResponse(
            matched=False, agent=None, method="fallback", message=FALLBACK_MESSAGE
        )


def agent_by_name(name: str | None) -> AgentPersonality | None:
    if not name:
        return None
    try:
        return AgentPersonality(name)
    except ValueError:
        return None
