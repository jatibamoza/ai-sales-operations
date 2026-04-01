# HU-006: Web UI Dashboard

## User Story
**As a** sales manager,
**I want** a web dashboard that displays all AI-processed lead data in one view,
**So that** I can oversee the pipeline and ensure the team is acting on the right opportunities.

## Acceptance Criteria

### Lead Overview
- [ ] Display all 15 leads in a table/card view
- [ ] Show key info: company name, contact, status, priority rating, assigned agent
- [ ] Visual indicators for priority (Hot/Warm/Cold) and flags (spam, duplicate, returning)
- [ ] Filter and sort capabilities (by priority, status, agent, industry)

### Lead Detail View
- [ ] Click a lead to see full details
- [ ] Show AI-generated intelligence summary
- [ ] Show matched listings with reasoning
- [ ] Show assigned agent with routing reasoning
- [ ] Show related Account and Opportunity data if they exist
- [ ] Show any flags or warnings (spam, duplicate, urgency)

### Listings View
- [ ] Display matched listings for each lead
- [ ] Show listing details: building, area, price, capacity, amenities
- [ ] Visual match score or ranking

### Agent Workload View
- [ ] Show each agent and their assigned leads
- [ ] Workload distribution visualisation

### Sync Status
- [ ] Show sync history log
- [ ] Visual status for each lead: synced/pending/error
- [ ] Ability to trigger processing for individual leads or all at once

## Technical Notes
- Built with React + Vite + TypeScript
- Responsive design
- Communicates with backend API via REST
- Clean, professional UI appropriate for a Salesforce consultancy assessment
