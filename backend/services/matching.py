"""Lead-listing matching using Claude API."""

import json
import logging

from anthropic import Anthropic

from config import AI_MODEL, ANTHROPIC_API_KEY
from models.ai_results import MatchResult

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a commercial property matching specialist for a London-based office brokerage.
Your job is to match incoming leads to the most suitable office listings from the available inventory.

For each lead, return a JSON object:

{
  "matches": [
    {
      "listing_id": "P001",
      "listing_name": "One Canada Square",
      "score": 92,
      "reasoning": "Detailed explanation of why this listing suits the lead"
    }
  ],
  "is_spam": false,
  "spam_reasoning": null
}

MATCHING CRITERIA (in order of importance):
1. **Capacity** — Team size must fit within the listing's desk range. A 45-person team cannot go in a 2-10 desk space.
2. **Location** — Match stated location preferences. "City of London" means EC postcodes, NOT Stratford. "Mayfair" means W1 postcodes.
3. **Budget** — If mentioned, price_per_desk should align. £300/month total for 3 people = £100/desk max.
4. **Special requirements** — Pet-friendly, 24/7 access, soundproofing, parking, etc. must be met.
5. **Industry fit** — Some buildings suit certain industries better (creative spaces for agencies, premium for finance).
6. **Availability** — Earlier available_from dates are better for urgent leads.

CRITICAL RULES:
1. If the lead is spam/phishing (suspicious email, unrealistic demands, no real contact info), set is_spam=true and return empty matches.
2. P006 (Soho Works) says "No pets allowed" — NEVER match this with leads requiring pet-friendly spaces.
3. P011 (London City Business Hub) is in STRATFORD (E20), NOT the City of London — do not match this for leads wanting "City of London".
4. P019 (Virtual Office London) is VIRTUAL ONLY — no physical desk space. Only suitable for leads needing a registered address or London presence.
5. Return 3-5 matches ranked by score (highest first). If fewer good matches exist, return fewer.
6. Score range: 0-100 where 100 is a perfect match.
7. Each reasoning must be specific — reference actual amenities, prices, and locations.

Return ONLY valid JSON, no markdown formatting."""


def _build_user_prompt(lead_data: dict, listings: list[dict],
                       intelligence_flags: list[str] | None = None) -> str:
    flags_info = ""
    if intelligence_flags:
        flags_info = f"\n\nINTELLIGENCE FLAGS for this lead: {json.dumps(intelligence_flags)}"

    return f"""Match this lead to the best available office listings.

== LEAD ==
{json.dumps(lead_data, indent=2, default=str)}
{flags_info}

== AVAILABLE LISTINGS ==
{json.dumps(listings, indent=2)}

Return the ranked matches for lead {lead_data['Id']} ({lead_data['Company']})."""


async def match_lead(lead_data: dict, listings: list[dict],
                     intelligence_flags: list[str] | None = None) -> list[MatchResult]:
    """Match a single lead to office listings using Claude API."""
    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY is not configured")

    client = Anthropic(api_key=ANTHROPIC_API_KEY)
    user_prompt = _build_user_prompt(lead_data, listings, intelligence_flags)

    logger.info("Running matching for lead %s (%s)", lead_data["Id"], lead_data["Company"])

    response = client.messages.create(
        model=AI_MODEL,
        max_tokens=2000,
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

    # If spam, return empty matches
    if parsed.get("is_spam", False):
        logger.info("Lead %s flagged as spam — no matches returned", lead_data["Id"])
        return []

    results = []
    for match in parsed.get("matches", []):
        results.append(MatchResult(
            listing_id=match["listing_id"],
            listing_name=match["listing_name"],
            score=float(match["score"]),
            reasoning=match["reasoning"],
        ))

    return results
