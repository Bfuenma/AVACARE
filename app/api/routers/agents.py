from fastapi import APIRouter

from app.agents import AGENT_REGISTRY

router = APIRouter(prefix="/api/agents", tags=["agents"])


@router.get("")
def list_agents() -> list[dict[str, object]]:
    return [
        {
            "personality": definition.personality.value,
            "keypad": definition.keypad,
            "keywords": list(definition.keywords),
            "system_prompt": definition.system_prompt,
        }
        for definition in AGENT_REGISTRY.values()
    ]
