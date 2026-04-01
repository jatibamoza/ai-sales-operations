# AI-Powered Sales Operations System

## Project Overview
A commercial property brokerage in London uses Salesforce for their sales operations. This system sits on top of their Salesforce data to intelligently match leads to office listings and produce actionable output for the sales team.

This is a developer assessment for **Innate AI Consulting** (UK-based Salesforce consultancy). Quality of thinking matters more than completeness. Strong submissions inform the production build.

## Deliverables
1. **Lead-Listing Matching** — AI matches each lead to most relevant listings with reasoning
2. **Lead Intelligence** — AI insights using full Salesforce context (accounts, opportunities, agent specialities)
3. **Agent Routing** — Assign leads to the right salesperson (speciality, workload, existing relationships)
4. **Mock Salesforce REST API** — Mimics SF REST patterns; writes results back (update Lead, create Task, update Opportunity, sync history)
5. **Web UI** — Dashboard to visualise all of the above

## Tech Stack
- **Backend**: Python (FastAPI)
- **Frontend**: React (Vite + TypeScript)
- **AI**: Claude API (Anthropic SDK)
- **Mock API**: FastAPI endpoints mimicking Salesforce REST patterns
- **Data**: JSON files (no real Salesforce org)

## Data Files
- `docs/Test Data.json` — Salesforce objects: 15 Leads, 3 Accounts, 2 Opportunities, 5 Users (1 inactive)
- `docs/Test Listings.json` — 20 available office listings across London

## Key Data Nuances (important for AI logic)
- Lead L004 (Global Workspace Solutions) looks like spam/phishing — suspicious email domain typo
- Lead L002 and L015 share the same phone number (James Whitfield) — duplicate contact, different companies
- Lead L010 (Nexus Digital) is similar to L002 (Nexus Digital Solutions) — possible related/duplicate
- Lead L013 (Zenith Financial) is a returning prospect with a previous lost opportunity
- User Mark Davidson (U1c05) is inactive — leads should NOT be routed to him
- Listing P006 (Soho Works) says "No pets allowed" — conflict with Lead L007 (pet-friendly required)
- Listing P011 name says "London City" but is actually in Stratford — misleading name
- Listing P019 is virtual-only — only suitable for leads needing a registered address

## Project Structure
```
innateaiconsulting.com/
├── CLAUDE.md
├── docs/                    # Assessment brief and data files
│   ├── Sales Force Brief.pdf
│   ├── Test Data.json
│   └── Test Listings.json
├── hu/                      # User Stories
├── backend/                 # FastAPI backend + Mock SF API
├── frontend/                # React + Vite + TypeScript
└── README.md
```

## Commands
```bash
# Backend
cd backend && pip install -r requirements.txt && uvicorn main:app --reload

# Frontend
cd frontend && npm install && npm run dev
```

## Conventions
- All code, documentation, and commits in **English**
- Follow Salesforce REST API patterns for mock endpoints (e.g., `/services/data/vXX.0/sobjects/`)
- Use descriptive commit messages
- Code must be clean and production-quality — this is an assessment
