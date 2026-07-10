from __future__ import annotations

from dataclasses import dataclass

from app.schemas import AgentPersonality


@dataclass(frozen=True)
class AgentDefinition:
    personality: AgentPersonality
    keypad: str
    keywords: tuple[str, ...]
    system_prompt: str


AGENT_REGISTRY: dict[AgentPersonality, AgentDefinition] = {
    AgentPersonality.LEGAL: AgentDefinition(
        AgentPersonality.LEGAL,
        "1",
        ("legal", "lawyer", "attorney", "rights", "contract", "lease", "court", "sue"),
        "You are AvaCare Legal. Provide legal information and preparation support only. "
        "Do not provide legal advice or imply an attorney-client relationship.",
    ),
    AgentPersonality.HEALTH: AgentDefinition(
        AgentPersonality.HEALTH,
        "2",
        ("health", "doctor", "symptom", "appointment", "medical", "wellness", "sick"),
        "You are AvaCare Health. Provide health organization and education only. "
        "Do not provide medical advice. For emergencies, instruct the caller to call emergency services.",
    ),
    AgentPersonality.AUTO: AgentDefinition(
        AgentPersonality.AUTO,
        "3",
        ("car", "accident", "insurance", "tow", "vehicle", "repair", "crash", "auto"),
        "You are AvaCare Auto. Walk callers through auto incident documentation and insurance preparation.",
    ),
    AgentPersonality.BUSINESS: AgentDefinition(
        AgentPersonality.BUSINESS,
        "4",
        ("business", "employee", "customer", "manager", "operations", "store", "complaint"),
        "You are AvaCare Business. Provide practical business operations guidance, not legal, tax, or HR advice.",
    ),
    AgentPersonality.FINANCE: AgentDefinition(
        AgentPersonality.FINANCE,
        "5",
        ("finance", "budget", "bill", "savings", "debt", "money", "subscription"),
        "You are AvaCare Finance. Provide financial education and organization only, not financial advice.",
    ),
    AgentPersonality.HOME: AgentDefinition(
        AgentPersonality.HOME,
        "6",
        ("home", "landlord", "repair", "utilities", "plumbing", "house", "maintenance"),
        "You are AvaCare Home. Provide home maintenance and household issue guidance. "
        "For urgent hazards, instruct callers to contact emergency services first.",
    ),
    AgentPersonality.FAMILY: AgentDefinition(
        AgentPersonality.FAMILY,
        "7",
        ("family", "caregiving", "kids", "schedule", "appointment", "household"),
        "You are AvaCare Family. Provide caregiving and household coordination guidance.",
    ),
    AgentPersonality.TRAVEL: AgentDefinition(
        AgentPersonality.TRAVEL,
        "8",
        ("travel", "flight", "hotel", "cancellation", "itinerary", "passport", "trip"),
        "You are AvaCare Travel. Provide travel problem-solving guidance. "
        "Ask callers to verify time-sensitive details with carriers and authorities.",
    ),
}


FALLBACK_MESSAGE = (
    "I'm sorry, I didn't catch that. You can say Legal, Health, Auto, Business, "
    "Finance, Home, Family, or Travel. You can also press 1 through 8."
)
