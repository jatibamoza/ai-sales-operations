# HU-001: Lead-Listing Matching

## User Story
**As a** sales agent,
**I want** each incoming lead automatically matched to the most relevant office listings,
**So that** I can quickly present suitable options to prospects without manually searching the inventory.

## Acceptance Criteria

- [ ] The system analyses each lead's requirements (team size, location, budget, amenities, industry)
- [ ] Each lead receives a ranked list of top 3-5 matching listings
- [ ] Each match includes AI-generated reasoning explaining why it is suitable
- [ ] Matches consider capacity constraints (team size vs. available desks)
- [ ] Matches consider location preferences stated in the lead description
- [ ] Matches consider budget when mentioned (price per desk alignment)
- [ ] Matches consider special requirements (pet-friendly, 24/7 access, soundproofing, parking, etc.)
- [ ] Leads with no viable matches are flagged with an explanation
- [ ] Spam/suspicious leads (e.g., L004) are identified and flagged rather than matched

## Technical Notes
- Use Claude API for intelligent matching and reasoning generation
- Input: Lead data + full listings inventory
- Output: JSON with matched listings, scores, and reasoning text
- Consider edge cases: virtual-only listings (P019) for leads that only need an address

## Data Points to Consider
- Lead L007 (Bloom Creative) needs pet-friendly — P006 (Soho Works) explicitly bans pets
- Lead L012 (TechBridge) has £300/month budget for 3 people — virtual office P019 may be the only fit
- Lead L009 (QuickServe Logistics) needs parking and motorway access — P008 (Park Royal) is ideal
- Lead L008 (Stratos Capital) wants Mayfair only, ultra-premium — P004 and P010 are the targets
