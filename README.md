# AI-Powered Sales Operations System

An intelligent system that sits on top of Salesforce data to match commercial property leads to office listings, generate actionable sales intelligence, and route leads to the right agents — all powered by Claude AI.

## Features

- **Lead-Listing Matching** — AI matches each lead to the most relevant office listings with scored reasoning
- **Lead Intelligence** — Cross-references accounts, opportunities, and agent data to generate priority scores, detect duplicates, flag spam, and extract urgency signals
- **Agent Routing** — Assigns leads to the best salesperson based on speciality, workload, and existing relationships
- **Mock Salesforce REST API** — Mimics real Salesforce REST patterns (`/services/data/v59.0/sobjects/`) for reads, writes, and SOQL queries
- **Web Dashboard** — Interactive React UI to visualise leads, matches, agent workload, and sync history

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python (FastAPI) |
| Frontend | React (Vite + TypeScript + Tailwind CSS) |
| AI | Claude API (Anthropic SDK) |
| Data | JSON files (mock Salesforce data) |

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- [Anthropic API key](https://console.anthropic.com/)

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
uvicorn main:app --reload
```

Backend runs at http://localhost:8000. Swagger docs at http://localhost:8000/docs.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at http://localhost:5173.

### Usage

1. Start the backend (port 8000)
2. Start the frontend (port 5173)
3. Open http://localhost:5173
4. Click **"Process All"** to run AI analysis on all 15 leads
5. Explore lead details, matched listings, agent assignments, and sync history

## API Reference

### Mock Salesforce REST API

```
GET    /services/data/v59.0/sobjects/Lead/
GET    /services/data/v59.0/sobjects/Lead/{id}
PATCH  /services/data/v59.0/sobjects/Lead/{id}
GET    /services/data/v59.0/sobjects/Account/
GET    /services/data/v59.0/sobjects/Opportunity/
PATCH  /services/data/v59.0/sobjects/Opportunity/{id}
GET    /services/data/v59.0/sobjects/User/
POST   /services/data/v59.0/sobjects/Task/
GET    /services/data/v59.0/sobjects/Task/
GET    /services/data/v59.0/query/?q=SELECT...
```

### AI Processing API

```
POST   /api/process/lead/{lead_id}    # Process a single lead
POST   /api/process/all               # Process all leads
GET    /api/process/status             # Processing status
GET    /api/process/results/{lead_id}  # AI results for a lead
```

### Sync History

```
GET    /api/sync-history               # All sync operations
GET    /api/sync-history/{lead_id}     # Operations for a specific lead
```

## Architecture

Three-tier architecture: React frontend → FastAPI backend → Claude AI.

```
Frontend (React + Vite + TypeScript)
    │
    ▼  REST API
Backend (FastAPI)
    ├── Mock Salesforce REST API (data layer)
    ├── AI Processing Engine (Claude SDK)
    │     ├── Intelligence Service
    │     ├── Matching Service
    │     └── Routing Service
    └── Sync Service (write-back + history)
```

See [docs/architecture.md](docs/architecture.md) for the full system design.

## Data

- **15 leads** — Diverse enquiries including spam, duplicates, returning prospects, and urgent movers
- **20 office listings** — Across London from virtual offices (£49/desk) to ultra-premium Mayfair (£1,400/desk)
- **3 accounts** — Existing client relationships
- **2 opportunities** — Historical deal context (one lost, one in progress)
- **5 users** — Sales team with different specialities (one inactive)

## Key Design Decisions

- **Single FastAPI server** serves both the mock Salesforce API and the application API, keeping deployment simple
- **In-memory data store** loaded from JSON files — swappable for a real database
- **Pipeline processing order** (Intelligence → Matching → Routing → Sync) ensures each stage can use results from previous stages
- **Structured JSON output** from Claude API ensures consistent, parseable AI responses
- **Salesforce REST pattern fidelity** means the mock API could be swapped for a real Salesforce connected app with minimal changes

## Project Structure

```
├── backend/
│   ├── main.py              # FastAPI entry point
│   ├── config.py            # Environment configuration
│   ├── models/              # Pydantic data models
│   ├── routers/             # API route handlers
│   ├── services/            # Business logic
│   └── tests/               # pytest test suite
├── frontend/
│   └── src/
│       ├── api/             # API client layer
│       ├── components/      # Reusable UI components
│       ├── pages/           # Page-level views
│       ├── hooks/           # Custom React hooks
│       └── types/           # TypeScript definitions
├── docs/                    # Documentation + data files
└── hu/                      # User stories
```
