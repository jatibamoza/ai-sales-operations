"""Agent routing using Claude API."""

import json
import logging

from anthropic import Anthropic

from config import AI_MODEL, ANTHROPIC_API_KEY
from models.ai_results import RoutingResult

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a sales operations manager for a commercial property brokerage in London.
Your job is to assign incoming leads to the most appropriate sales agent based on speciality, relationships, and workload.

Return a JSON object:

{
  "agent_id": "0055g00000U1c01",
  "agent_name": "Sarah Palmer",
  "reasoning": "Detailed explanation of why this agent was chosen",
  "confidence": 0.95
}

ROUTING RULES (in priority order):
1. **NEVER assign to inactive agents.** Check the IsActive field — if false, that agent does not exist for routing purposes.
2. **Existing relationships first.** If the lead's company matches an existing Account, assign to the Account owner (if active).
3. **Speciality match.** Match the lead's industry to the agent's Speciality__c field.
4. **Workload balance.** Don't overload any single agent. Use the current assignment counts to spread work.
5. **Seniority for high-value leads.** Hot leads or high-budget leads should go to Senior Agents.
6. **Junior agents for low-priority.** Spam, cold leads, or simple enquiries can go to Junior Agents.

AGENT ROSTER:
- Sarah Palmer (Senior Agent) — Speciality: Tech & Creative — handles technology and creative industry leads
- Tom Richards (Senior Agent) — Speciality: Financial Services & Legal — handles finance and legal leads
- Emily Watson (Agent) — Speciality: SME & Startups — handles small businesses and startups
- James Cooper (Junior Agent) — No speciality — handles overflow, simple enquiries, and spam/review leads
- Mark Davidson (Agent) — Financial Services — **INACTIVE, DO NOT ASSIGN**

CRITICAL RULES:
1. Mark Davidson (U1c05) is INACTIVE. Never route leads to him, even if he was a previous Account owner.
2. If a lead's company has an existing Account owned by an INACTIVE agent, reassign to the next best active agent by speciality.
3. Confidence score: 0.0-1.0 indicating how confident you are in this assignment.
4. Consider if the lead is spam — spam leads should go to James Cooper (Junior) for review.

Return ONLY valid JSON, no markdown formatting."""


def _build_user_prompt(lead_data: dict, users: list[dict], accounts: list[dict],
                       intelligence_flags: list[str] | None = None,
                       current_workload: dict[str, int] | None = None) -> str:
    workload_info = ""
    if current_workload:
        workload_info = f"\n\nCURRENT WORKLOAD (leads assigned per agent): {json.dumps(current_workload)}"

    flags_info = ""
    if intelligence_flags:
        flags_info = f"\n\nINTELLIGENCE FLAGS for this lead: {json.dumps(intelligence_flags)}"

    return f"""Assign this lead to the best available sales agent.

== LEAD ==
{json.dumps(lead_data, indent=2, default=str)}
{flags_info}

== AGENTS ==
{json.dumps(users, indent=2)}

== EXISTING ACCOUNTS (for relationship detection) ==
{json.dumps(accounts, indent=2)}
{workload_info}

Assign lead {lead_data['Id']} ({lead_data['Company']}) to the best agent."""


async def route_lead(lead_data: dict, users: list[dict], accounts: list[dict],
                     intelligence_flags: list[str] | None = None,
                     current_workload: dict[str, int] | None = None) -> RoutingResult:
    """Route a single lead to the best agent using Claude API."""
    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY is not configured")

    client = Anthropic(api_key=ANTHROPIC_API_KEY)
    user_prompt = _build_user_prompt(lead_data, users, accounts, intelligence_flags, current_workload)

    logger.info("Running routing for lead %s (%s)", lead_data["Id"], lead_data["Company"])

    response = client.messages.create(
        model=AI_MODEL,
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    )

    raw = response.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1] if "\n" in raw else raw[3:]
        if raw.endswith("```"):
            raw = raw[:-3]
        raw = raw.strip()

    parsed = json.loads(raw)

    return RoutingResult(
        agent_id=parsed["agent_id"],
        agent_name=parsed["agent_name"],
        reasoning=parsed["reasoning"],
        confidence=float(parsed["confidence"]),
    )
