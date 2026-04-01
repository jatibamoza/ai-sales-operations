# AI-Powered Sales Operations System

An intelligent system that sits on top of Salesforce data to match commercial property leads to office listings, generate actionable sales intelligence, and route leads to the right agents — all powered by Claude AI.

## Features

- **Lead-Listing Matching** — AI matches each lead to the most relevant office listings with scored reasoning
- **Lead Intelligence** — Cross-references accounts, opportunities, and agent data to generate priority scores, detect duplicates, flag spam, and extract urgency signals
- **Agent Routing** — Assigns leads to the best salesperson based on speciality, workload, and existing relationships
- **Mock Salesforce REST API** — Mimics real Salesforce REST patterns (`/services/data/v59.0/sobjects/`) for reads, writes, and SOQL queries
- **Web Dashboard** — Interactive React UI to visualise leads, matches, agent workload, and sync history
- **80-Test QA Suite** — Comprehensive pytest suite covering API endpoints, data integrity, and all edge cases

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python (FastAPI) |
| Frontend | React (Vite + TypeScript + Tailwind CSS) |
| AI | Claude API (Anthropic SDK) |
| Data | JSON files (mock Salesforce data) |
| Testing | pytest + pytest-asyncio |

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

## Testing

```bash
cd backend
python -m pytest tests/ -v
```

**80 tests** across 5 test files, all passing:

| Test File | Tests | Coverage |
|-----------|-------|----------|
| `test_salesforce_api.py` | 22 | SF REST endpoints, response formats, SOQL queries |
| `test_data_store.py` | 20 | Data loading, CRUD, queries, referential integrity |
| `test_edge_cases.py` | 24 | Spam detection, duplicates, returning prospects, pet conflicts, virtual-only listings |
| `test_processing.py` | 9 | Processing endpoints, Pydantic model validation |
| `test_sync.py` | 5 | Sync logging, field change tracking, lead filtering |

## API Reference

### Mock Salesforce REST API

```
GET    /services/data/v59.0/sobjects/Lead/
GET    /services/data/v59.0/sobjects/Lead/{id}
PATCH  /services/data/v59.0/sobjects/Lead/{id}
GET    /services/data/v59.0/sobjects/Account/
GET    /services/data/v59.0/sobjects/Account/{id}
GET    /services/data/v59.0/sobjects/Opportunity/
GET    /services/data/v59.0/sobjects/Opportunity/{id}
PATCH  /services/data/v59.0/sobjects/Opportunity/{id}
GET    /services/data/v59.0/sobjects/User/
GET    /services/data/v59.0/sobjects/User/{id}
POST   /services/data/v59.0/sobjects/Task/
GET    /services/data/v59.0/sobjects/Task/
GET    /services/data/v59.0/query/?q=SELECT...
```

### AI Processing API

```
POST   /api/process/lead/{lead_id}    # Process a single lead
POST   /api/process/all               # Process all leads
GET    /api/process/status             # Processing status per lead
GET    /api/process/results/{lead_id}  # AI results for a lead
```

### Other Endpoints

```
GET    /api/listings/                  # All office listings
GET    /api/listings/{id}              # Single listing
GET    /api/sync-history/              # All sync operations
GET    /api/sync-history/{lead_id}     # Sync ops for a specific lead
GET    /health                         # Health check + AI key status
```

## Architecture

Three-tier architecture: React frontend → FastAPI backend → Claude AI.

```
Frontend (React + Vite + TypeScript + Tailwind)
    │
    ▼  REST API (via Vite proxy)
Backend (FastAPI)
    ├── Mock Salesforce REST API (in-memory data store)
    ├── AI Processing Pipeline (Claude SDK)
    │     ├── Intelligence Service (priority, flags, cross-references)
    │     ├── Matching Service (lead-to-listing scoring)
    │     └── Routing Service (agent assignment)
    └── Sync Service (write-back + history logging)
```

See [docs/architecture.md](docs/architecture.md) for the full system design.

## Salesforce Integration Path

This system is built as a **mock-first prototype** — the Mock Salesforce REST API mimics real SF patterns so the transition to a live Salesforce org requires minimal code changes.

### What changes for production

| Layer | Mock (current) | Production |
|-------|---------------|------------|
| Authentication | None (local) | OAuth 2.0 via Salesforce Connected App |
| Data source | JSON files in memory | Salesforce REST API (`login.salesforce.com`) |
| Base URL | `http://localhost:8000/services/data/v59.0/` | `https://{instance}.salesforce.com/services/data/v59.0/` |
| Write-back | In-memory updates | Real PATCH/POST to Salesforce org |
| Custom fields | Assumed in schema | Deploy via Metadata API or Change Set |

### Connected App setup

To connect to a real Salesforce org:

1. **Create a Connected App** in Salesforce Setup
   - Enable OAuth settings
   - Scopes: `api`, `refresh_token`
   - Callback URL: your deployment URL

2. **OAuth 2.0 flow** — Replace the mock data store with authenticated SF REST calls:
   ```
   POST https://login.salesforce.com/services/oauth2/token
   grant_type=client_credentials
   client_id={consumer_key}
   client_secret={consumer_secret}
   ```

3. **Swap the data layer** — The `DataStore` singleton can be replaced with a `SalesforceClient` class that makes real HTTP calls. The router layer stays identical since it already follows SF REST patterns.

### Custom fields to deploy

The system uses these custom fields that would need to be created in the Salesforce org:

| Object | Field | Type | Purpose |
|--------|-------|------|---------|
| Lead | `Recommended_Listings__c` | Text(255) | Comma-separated listing IDs from AI matching |
| Lead | `Custom_Notes__c` | Long Text | AI-generated insights and flags |
| User | `Speciality__c` | Text(100) | Agent industry specialisation |
| Opportunity | `Loss_Reason__c` | Text(255) | Reason for lost deals |

### Why this architecture works for SF integration

- **URL pattern fidelity** — The mock API uses real Salesforce REST URL patterns (`/services/data/v59.0/sobjects/{Object}/`), so the frontend and AI services don't need to change when pointing to a real org
- **Response format matching** — List responses use `{totalSize, done, records}` wrapper; creates return `{id, success, errors}`; updates return `204 No Content` — all matching SF conventions
- **SOQL query support** — The mock query endpoint parses `SELECT ... FROM ... WHERE ...` syntax, same as the real SF Query API
- **Sync history as audit trail** — In production, this becomes a custom object (`Sync_Log__c`) for compliance and debugging

## Key Design Decisions

- **Single FastAPI server** serves both the mock Salesforce API and the application API, keeping deployment simple
- **In-memory data store** loaded from JSON files — singleton pattern with CRUD operations and sync logging
- **Pipeline processing order** (Intelligence → Matching → Routing → Sync) ensures each stage can use results from previous stages
- **Structured JSON output** from Claude API ensures consistent, parseable AI responses via detailed system prompts
- **Salesforce REST pattern fidelity** — response formats (201/204 status codes, `{totalSize, done, records}` wrappers) mean the mock API could be swapped for a real Salesforce connected app
- **GitHub Flow** branching strategy — all code merged via PRs, clean commit history across 7 phases
- **Edge case awareness baked into prompts** — AI prompts explicitly reference data nuances (spam patterns, duplicates, inactive agents, pet conflicts, misleading location names)

## Data

- **15 leads** — Diverse enquiries including spam, duplicates, returning prospects, and urgent movers
- **20 office listings** — Across London from virtual offices (£49/desk) to ultra-premium Mayfair (£1,400/desk)
- **3 accounts** — Existing client relationships
- **2 opportunities** — Historical deal context (one lost, one in progress)
- **5 users** — Sales team with different specialities (one inactive)

## Project Structure

```
├── backend/
│   ├── main.py              # FastAPI entry point + CORS + logging
│   ├── config.py            # Environment configuration
│   ├── models/              # Pydantic models (SF objects, AI results, sync)
│   ├── routers/             # API route handlers (SF, processing, sync, listings)
│   ├── services/            # Business logic (data store, AI pipeline, sync)
│   └── tests/               # 80 pytest tests
├── frontend/
│   └── src/
│       ├── api/             # Typed axios API client
│       ├── components/      # UI components (badges, layout, shared)
│       ├── pages/           # Dashboard, LeadDetail, Listings, Agents, SyncHistory
│       ├── hooks/           # useLeads, useProcessing, useSyncHistory
│       ├── types/           # TypeScript interfaces
│       └── utils/           # Formatters, constants
├── docs/                    # Architecture, workflow plan, data files
└── hu/                      # User stories (HU-001 through HU-007)
```
