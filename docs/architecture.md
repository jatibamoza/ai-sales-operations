# Architecture — AI-Powered Sales Operations System

## System Overview

A three-tier architecture with a React frontend, a FastAPI backend, and Claude AI as the intelligence layer. The backend serves dual purpose: it exposes the application API and hosts a mock Salesforce REST API that mimics real Salesforce patterns.

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (React)                       │
│              Vite + TypeScript + Tailwind                 │
│                                                           │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌─────────────┐ │
│  │ Dashboard │ │  Lead    │ │  Agent   │ │    Sync     │ │
│  │ Overview  │ │  Detail  │ │ Workload │ │   History   │ │
│  └──────────┘ └──────────┘ └──────────┘ └─────────────┘ │
│                        │                                  │
│                   REST API calls                          │
└────────────────────────┼──────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   Backend (FastAPI)                       │
│                                                           │
│  ┌─────────────────────────────────────────────────────┐ │
│  │              Application API Layer                   │ │
│  │  POST /api/process/lead/{id}                        │ │
│  │  POST /api/process/all                              │ │
│  │  GET  /api/process/status                           │ │
│  │  GET  /api/process/results/{id}                     │ │
│  └─────────────────────┬───────────────────────────────┘ │
│                         │                                 │
│  ┌─────────────────────┼───────────────────────────────┐ │
│  │           Service Layer (Business Logic)             │ │
│  │                      │                               │ │
│  │  ┌──────────┐ ┌─────┴────┐ ┌─────────┐ ┌────────┐  │ │
│  │  │ Matching │ │ Intelli- │ │ Routing │ │  Sync  │  │ │
│  │  │ Service  │ │  gence   │ │ Service │ │Service │  │ │
│  │  └────┬─────┘ └────┬─────┘ └────┬────┘ └───┬────┘  │ │
│  │       └─────────────┴────────────┘          │       │ │
│  │                     │                       │       │ │
│  │              ┌──────┴──────┐    ┌──────────┴─────┐  │ │
│  │              │  Claude AI  │    │  SF Data Store │  │ │
│  │              │  (Anthropic │    │  (In-Memory)   │  │ │
│  │              │   SDK)      │    │                │  │ │
│  │              └─────────────┘    └────────────────┘  │ │
│  └─────────────────────────────────────────────────────┘ │
│                                                           │
│  ┌─────────────────────────────────────────────────────┐ │
│  │          Mock Salesforce REST API Layer              │ │
│  │  GET/PATCH /services/data/v59.0/sobjects/Lead/      │ │
│  │  GET/PATCH /services/data/v59.0/sobjects/Opportunity│ │
│  │  GET       /services/data/v59.0/sobjects/Account/   │ │
│  │  GET       /services/data/v59.0/sobjects/User/      │ │
│  │  POST      /services/data/v59.0/sobjects/Task/      │ │
│  │  GET       /services/data/v59.0/query/              │ │
│  │  GET       /api/sync-history                        │ │
│  └─────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

## Project Structure

```
ai-sales-operations/
├── CLAUDE.md                          # Project instructions for AI tools
├── README.md                          # Setup and usage documentation
├── .env.example                       # Environment variable template
│
├── docs/                              # Documentation (English)
│   ├── Sales Force Brief.pdf          # Original assessment brief
│   ├── Test Data.json                 # Salesforce mock data
│   ├── Test Listings.json             # Office listings data
│   ├── architecture.md                # This file
│   └── workflow-plan.md               # Team workflow plan
│
├── docs-esp/                          # Documentation (Spanish)
│
├── hu/                                # User Stories (English)
│   ├── HU-001-lead-listing-matching.md
│   ├── HU-002-lead-intelligence.md
│   ├── HU-003-agent-routing.md
│   ├── HU-004-mock-salesforce-api.md
│   ├── HU-005-salesforce-sync-operations.md
│   ├── HU-006-web-ui-dashboard.md
│   └── HU-007-ai-processing-engine.md
│
├── hu-esp/                            # User Stories (Spanish)
│
├── .claude/
│   └── skills/                        # Claude Code Skills (team)
│       ├── orchestrator/SKILL.md
│       ├── backend/SKILL.md
│       ├── ai-engine/SKILL.md
│       ├── frontend/SKILL.md
│       ├── qa/SKILL.md
│       └── github-ops/SKILL.md
│
├── backend/
│   ├── main.py                        # FastAPI application entry point
│   ├── requirements.txt               # Python dependencies
│   ├── .env.example                   # Backend env template
│   ├── config.py                      # App configuration (env vars, constants)
│   │
│   ├── models/                        # Pydantic data models
│   │   ├── __init__.py
│   │   ├── salesforce.py              # Lead, Account, Opportunity, User, Task
│   │   ├── ai_results.py             # MatchResult, Intelligence, RoutingResult
│   │   └── sync.py                    # SyncHistoryEntry
│   │
│   ├── routers/                       # API route handlers
│   │   ├── __init__.py
│   │   ├── salesforce.py              # Mock SF REST API endpoints
│   │   ├── processing.py             # AI processing endpoints
│   │   └── sync.py                    # Sync history endpoints
│   │
│   ├── services/                      # Business logic layer
│   │   ├── __init__.py
│   │   ├── data_store.py             # In-memory Salesforce data store
│   │   ├── matching.py               # Lead-listing matching (Claude AI)
│   │   ├── intelligence.py           # Lead intelligence (Claude AI)
│   │   ├── routing.py                # Agent routing (Claude AI)
│   │   ├── processing.py            # Orchestrates AI pipeline
│   │   └── sync.py                    # Salesforce sync operations
│   │
│   └── tests/                         # Backend tests
│       ├── __init__.py
│       ├── conftest.py                # Test fixtures
│       ├── test_salesforce_api.py     # Mock SF API tests
│       ├── test_matching.py           # Matching logic tests
│       ├── test_intelligence.py       # Intelligence tests
│       ├── test_routing.py            # Routing tests
│       └── test_sync.py              # Sync operation tests
│
└── frontend/
    ├── package.json
    ├── vite.config.ts
    ├── tsconfig.json
    ├── tailwind.config.js
    ├── index.html
    │
    ├── public/
    │   └── favicon.ico
    │
    └── src/
        ├── main.tsx                   # React entry point
        ├── App.tsx                    # Root component + routing
        ├── index.css                  # Global styles (Tailwind)
        │
        ├── api/                       # API client layer
        │   ├── client.ts             # Axios/fetch base configuration
        │   ├── leads.ts              # Lead API calls
        │   ├── listings.ts           # Listing API calls
        │   ├── processing.ts         # AI processing API calls
        │   └── sync.ts              # Sync history API calls
        │
        ├── components/                # Reusable UI components
        │   ├── Layout/
        │   │   ├── Header.tsx
        │   │   ├── Sidebar.tsx
        │   │   └── Layout.tsx
        │   ├── LeadTable/
        │   │   ├── LeadTable.tsx
        │   │   ├── LeadRow.tsx
        │   │   └── LeadFilters.tsx
        │   ├── LeadDetail/
        │   │   ├── LeadInfo.tsx
        │   │   ├── IntelligenceSummary.tsx
        │   │   ├── MatchedListings.tsx
        │   │   └── RoutingInfo.tsx
        │   ├── ListingCard/
        │   │   └── ListingCard.tsx
        │   ├── AgentWorkload/
        │   │   ├── AgentCard.tsx
        │   │   └── WorkloadChart.tsx
        │   └── SyncHistory/
        │       ├── SyncLog.tsx
        │       └── SyncStatusBadge.tsx
        │
        ├── pages/                     # Page-level components
        │   ├── Dashboard.tsx          # Main overview page
        │   ├── LeadDetailPage.tsx     # Individual lead view
        │   ├── ListingsPage.tsx       # Listings browser
        │   ├── AgentsPage.tsx         # Agent workload view
        │   └── SyncHistoryPage.tsx    # Sync log view
        │
        ├── hooks/                     # Custom React hooks
        │   ├── useLeads.ts
        │   ├── useProcessing.ts
        │   └── useSyncHistory.ts
        │
        ├── types/                     # TypeScript type definitions
        │   ├── lead.ts
        │   ├── listing.ts
        │   ├── agent.ts
        │   ├── ai-results.ts
        │   └── sync.ts
        │
        └── utils/                     # Utility functions
            ├── formatters.ts
            └── constants.ts
```

## Technology Decisions

### Backend: FastAPI (Python)

**Why FastAPI:**
- Native async support for AI API calls (Claude SDK)
- Automatic OpenAPI/Swagger documentation
- Pydantic models for request/response validation
- Excellent performance for I/O-bound workloads
- Matches assessment requirement

**Key Dependencies:**
| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework |
| `uvicorn` | ASGI server |
| `anthropic` | Claude AI SDK |
| `pydantic` | Data validation and models |
| `python-dotenv` | Environment configuration |
| `pytest` | Testing framework |
| `httpx` | Async test client |

### Frontend: React + Vite + TypeScript

**Why this stack:**
- Vite: fastest build tool, instant HMR
- TypeScript: type safety across API boundaries
- Tailwind CSS: rapid, consistent, professional styling
- React Router: client-side routing for SPA
- Matches assessment requirement

**Key Dependencies:**
| Package | Purpose |
|---------|---------|
| `react` + `react-dom` | UI library |
| `react-router-dom` | Client-side routing |
| `tailwindcss` | Utility-first CSS |
| `axios` | HTTP client |
| `lucide-react` | Icons |

### AI: Claude API (Anthropic SDK)

**Why Claude:**
- Required by assessment
- Excellent structured output (JSON mode)
- Strong reasoning capabilities for matching logic
- Model: `claude-sonnet-4-6` (quality/speed balance per HU-007)

**Prompt Architecture:**
- Single comprehensive prompt per lead with full context
- System prompt defines the role and output schema
- User prompt provides all data (lead + listings + accounts + opportunities + users)
- JSON output mode for consistent parsing

## Design Patterns

### Backend Patterns

1. **Repository Pattern** — `DataStore` class abstracts data access, making it easy to swap JSON files for a real DB later
2. **Service Layer** — Business logic isolated in service classes, decoupled from HTTP layer
3. **Router/Controller Pattern** — FastAPI routers handle HTTP concerns only, delegate to services
4. **Pipeline Pattern** — AI processing follows a sequential pipeline: Intelligence → Matching → Routing → Sync

### Frontend Patterns

1. **Component Composition** — Small, focused components composed into pages
2. **Custom Hooks** — Data fetching and state logic encapsulated in hooks
3. **API Client Layer** — Centralized HTTP configuration with typed responses
4. **Page/Component Split** — Pages handle layout and data flow; components handle rendering

### Cross-Cutting Concerns

1. **Error Handling** — Graceful degradation at every layer; AI failures don't crash the system
2. **CORS** — Configured for local development (frontend port → backend port)
3. **Environment Config** — API keys and settings via `.env` files, never hardcoded
4. **Type Safety** — Pydantic on backend, TypeScript on frontend, shared schema concepts

## Data Flow

### AI Processing Pipeline

```
1. Trigger (POST /api/process/lead/{id} or /api/process/all)
       │
       ▼
2. Load Context
   ├── Lead data from DataStore
   ├── All listings
   ├── All accounts (cross-reference)
   ├── All opportunities (history)
   └── All users (routing)
       │
       ▼
3. Intelligence Service (Claude API)
   ├── Priority scoring (Hot/Warm/Cold)
   ├── Duplicate detection (L002↔L015, L002↔L010)
   ├── Spam detection (L004)
   ├── Urgency extraction
   ├── Budget normalisation
   └── Cross-reference insights
       │
       ▼
4. Matching Service (Claude API)
   ├── Rank top 3-5 listings per lead
   ├── Score each match
   ├── Generate reasoning
   └── Flag conflicts (L007↔P006 pets)
       │
       ▼
5. Routing Service (Claude API)
   ├── Match speciality to industry
   ├── Check existing Account ownership
   ├── Balance workload
   ├── Exclude inactive agents
   └── Generate routing reasoning
       │
       ▼
6. Sync Service
   ├── PATCH Lead (rating, owner, recommended listings, notes)
   ├── POST Task (follow-up for assigned agent)
   ├── PATCH Opportunity (if exists — update stage)
   └── Log all operations to sync history
       │
       ▼
7. Return Results (JSON)
   └── Intelligence + Matches + Routing + Sync Status
```

### Frontend Data Flow

```
User Action (e.g., click "Process All")
       │
       ▼
API Client (axios) → POST /api/process/all
       │
       ▼
Custom Hook (useProcessing) manages loading/error/data states
       │
       ▼
Component re-renders with new data
       │
       ▼
Dashboard shows updated leads with AI results
```

## Security Considerations

- API keys stored in `.env` (never committed — `.gitignore`)
- `.env.example` provided with placeholder values
- No real Salesforce credentials involved
- Input validation via Pydantic models
- CORS restricted to known origins

## Scalability Notes

While this is an assessment/prototype, the architecture is designed so that:
- `DataStore` can be swapped for a real database
- Mock SF API can be replaced with real Salesforce connected app
- AI services can be individually scaled or cached
- Frontend can add real-time updates via WebSocket if needed
