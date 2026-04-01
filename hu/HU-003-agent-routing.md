# HU-003: Agent Routing

## User Story
**As a** sales manager,
**I want** each lead automatically assigned to the most appropriate sales agent,
**So that** leads are handled by the right specialist and workload is distributed fairly.

## Acceptance Criteria

- [ ] Each lead is assigned to one active sales agent
- [ ] Routing considers agent speciality match (industry/sector alignment)
- [ ] Routing considers existing relationships (if lead's company has an existing Account with an owner)
- [ ] Routing considers current workload (balanced distribution)
- [ ] Inactive agents (e.g., Mark Davidson) are excluded from routing
- [ ] The system provides reasoning for each routing decision
- [ ] When an existing Account owner exists, that agent gets priority for related leads
- [ ] Low-priority or spam leads are routed to junior agents or flagged for review

## Technical Notes
- Input: Lead data + Users (with specialities and active status) + Accounts (ownership)
- Output: JSON with assigned agent ID, name, and routing reasoning

## Agent Roster
| Agent | Role | Speciality | Active |
|-------|------|-----------|--------|
| Sarah Palmer | Senior Agent | Tech & Creative | Yes |
| Tom Richards | Senior Agent | Financial Services & Legal | Yes |
| Emily Watson | Agent | SME & Startups | Yes |
| James Cooper | Junior Agent | None | Yes |
| Mark Davidson | Agent | Financial Services | **No** |

## Routing Rules to Consider
- L002 (Nexus Digital) → Sarah Palmer (existing Account owner + Tech speciality)
- L005 (Meridian Legal) → Tom Richards (Legal speciality + agent Tom already spoke with them)
- L008 (Stratos Capital) → Tom Richards (Financial Services + agent Sarah took the call but Tom is specialist)
- L013 (Zenith Financial) → Tom Richards (Financial Services, but original owner Mark is inactive — reassign)
- L012 (TechBridge) → Emily Watson (SME & Startups speciality)
- L004 (spam lead) → James Cooper (Junior) or flagged for review
