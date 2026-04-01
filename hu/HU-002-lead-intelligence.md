# HU-002: Lead Intelligence

## User Story
**As a** sales agent,
**I want** AI-generated intelligence briefings for each lead using all available Salesforce context,
**So that** I can prioritise my pipeline and personalise my outreach effectively.

## Acceptance Criteria

- [ ] Each lead receives an AI-generated intelligence summary
- [ ] The summary includes a priority score/rating (e.g., Hot, Warm, Cold)
- [ ] Insights cross-reference existing Accounts to identify returning or related prospects
- [ ] Insights cross-reference historical Opportunities to surface past interactions and outcomes
- [ ] The system identifies potential duplicates or related leads (same contact across leads)
- [ ] The system flags suspicious or low-quality leads with reasoning
- [ ] Urgency signals are extracted from lead descriptions (e.g., "lease expiring in 3 weeks")
- [ ] Budget indicators are extracted and normalised where possible
- [ ] Recommendations for outreach approach are included

## Technical Notes
- Use Claude API to synthesise all available context into actionable insights
- Input: Lead data + Accounts + Opportunities + Users
- Output: JSON with priority rating, insights array, flags, and recommended actions

## Data Points to Consider
- L002 (Nexus Digital Solutions) has an existing Account and open Opportunity — agent should be briefed
- L013 (Zenith Financial) has a previous lost Opportunity — re-engagement strategy needed
- L004 (Global Workspace Solutions) has a suspicious email domain typo ("g1obal" with a number 1)
- L015 (James Whitfield / Aurelia Investments) shares phone with L002 — same person, different company
- L003 (GreenPath Advisory) was referred by existing client Apex Partners — leverage that relationship
- L011 (Harrison & Webb) was referred by David Wheeler — referral source matters for approach
