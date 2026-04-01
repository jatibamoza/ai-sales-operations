"""Lead intelligence analysis using Claude API."""

import json
import logging

from anthropic import Anthropic

from config import AI_MODEL, ANTHROPIC_API_KEY
from models.ai_results import IntelligenceResult

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a senior sales intelligence analyst for a commercial property brokerage in London.
Your job is to analyse incoming leads and produce actionable intelligence briefings.

You have access to the company's full Salesforce data: existing Accounts, historical Opportunities, and the sales team roster.

For each lead, you must produce a JSON analysis with these fields:

{
  "priority": "Hot" | "Warm" | "Cold",
  "priority_reasoning": "Brief explanation of the priority rating",
  "budget_estimate": "Estimated budget as text, e.g. '£550-650/desk/month' or 'Unknown'",
  "urgency": "Immediate" | "Short-term" | "Medium-term" | "Long-term",
  "insights": ["Array of key insight strings about this lead"],
  "flags": ["Array of flag strings: spam, duplicate, returning_prospect, referred, urgent, competitor_mention, etc."],
  "recommended_actions": ["Array of recommended next steps for the sales agent"],
  "cross_references": ["Array of strings noting any connections to existing Accounts, Opportunities, or other Leads"]
}

CRITICAL RULES:
1. Check email domains carefully — typos like "g1obal" (number 1 instead of letter l) indicate spam/phishing.
2. Cross-reference phone numbers across ALL leads to detect duplicate contacts.
3. Cross-reference company names with existing Accounts to identify returning prospects.
4. Check if any Opportunity exists for the lead's company — especially "Closed Lost" ones (re-engagement opportunity).
5. Extract budget signals from the lead description and normalise to per-desk-per-month where possible.
6. Extract urgency signals — lease expiry dates, deadlines, "ASAP" language.
7. Note referral sources — if they mention an existing client, that's valuable context.
8. Note competitor mentions — the lead may be comparison shopping.
9. Check if the previous Account owner is still active — if inactive, flag for reassignment.

Return ONLY valid JSON, no markdown formatting."""


def _build_user_prompt(lead_data: dict, all_leads: list[dict], accounts: list[dict],
                       opportunities: list[dict], users: list[dict]) -> str:
    return f"""Analyse this lead and produce an intelligence briefing.

== LEAD TO ANALYSE ==
{json.dumps(lead_data, indent=2, default=str)}

== ALL LEADS (for duplicate/cross-reference detection) ==
{json.dumps(all_leads, indent=2, default=str)}

== EXISTING ACCOUNTS ==
{json.dumps(accounts, indent=2, default=str)}

== HISTORICAL OPPORTUNITIES ==
{json.dumps(opportunities, indent=2, default=str)}

== SALES TEAM ==
{json.dumps(users, indent=2, default=str)}

Produce the JSON intelligence briefing for lead {lead_data['Id']} ({lead_data['Company']})."""


async def analyse_lead(lead_data: dict, all_leads: list[dict], accounts: list[dict],
                       opportunities: list[dict], users: list[dict]) -> IntelligenceResult:
    """Run intelligence analysis on a single lead using Claude API."""
    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY is not configured")

    client = Anthropic(api_key=ANTHROPIC_API_KEY)
    user_prompt = _build_user_prompt(lead_data, all_leads, accounts, opportunities, users)

    logger.info("Running intelligence analysis for lead %s (%s)", lead_data["Id"], lead_data["Company"])

    response = client.messages.create(
        model=AI_MODEL,
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    )

    raw = response.content[0].text.strip()
    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1] if "\n" in raw else raw[3:]
        if raw.endswith("```"):
            raw = raw[:-3]
        raw = raw.strip()

    parsed = json.loads(raw)

    return IntelligenceResult(
        priority=parsed["priority"],
        priority_reasoning=parsed["priority_reasoning"],
        budget_estimate=parsed.get("budget_estimate"),
        urgency=parsed["urgency"],
        insights=parsed.get("insights", []),
        flags=parsed.get("flags", []),
        recommended_actions=parsed.get("recommended_actions", []),
        cross_references=parsed.get("cross_references", []),
    )
