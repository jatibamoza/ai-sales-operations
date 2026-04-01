# Workflow Plan — AI-Powered Sales Operations System

## Team Structure (Claude Code Skills)

| Skill | Role | Scope |
|-------|------|-------|
| `/orchestrator` | Project Manager | Orchestrates all phases, delegates, validates deliverables |
| `/backend` | Backend Developer | FastAPI, mock Salesforce REST API, data layer |
| `/ai-engine` | AI Engineer | Claude API integration, matching, intelligence, routing |
| `/frontend` | Frontend Developer | React + Vite + TypeScript dashboard |
| `/qa` | QA Engineer | Tests, code quality, edge case validation, data integrity |
| `/github-ops` | DevOps Engineer | Repository, commits, README, CI/CD, deployment |

## Phase Execution Plan

### Phase 1: Project Setup
**Owner:** `/github-ops`
**Duration:** First
**Deliverables:**
- [x] Initialize GitHub repository `ai-sales-operations`
- [ ] Create project directory structure (backend/, frontend/, docs/, hu/)
- [ ] Initialize backend (FastAPI + requirements.txt)
- [ ] Initialize frontend (Vite + React + TypeScript)
- [ ] Copy data files to appropriate locations
- [ ] Initial commit with project scaffold

**Exit Criteria:** Project runs with empty shell (backend starts, frontend renders placeholder)

---

### Phase 2: Mock Salesforce REST API
**Owner:** `/backend`
**HUs:** HU-004, HU-005
**Dependencies:** Phase 1 complete
**Deliverables:**
- [ ] Pydantic models for all Salesforce objects (Lead, Account, Opportunity, User, Task)
- [ ] In-memory data store loaded from JSON files
- [ ] GET endpoints for all objects (list + detail)
- [ ] SOQL-style query endpoint
- [ ] PATCH endpoints for Lead and Opportunity updates
- [ ] POST endpoint for Task creation
- [ ] Sync history logging for all write operations
- [ ] Salesforce-style response formats (201/204 status codes, SF JSON structure)

**Exit Criteria:** All CRUD operations work via API; sync history records every write

---

### Phase 3: AI Processing Engine
**Owner:** `/ai-engine`
**HUs:** HU-001, HU-002, HU-003, HU-007
**Dependencies:** Phase 2 complete (needs data access via mock API)
**Deliverables:**
- [ ] AI processing pipeline: Intelligence → Matching → Routing → Sync
- [ ] Lead-Listing Matching with ranked results and reasoning (HU-001)
- [ ] Lead Intelligence with priority scoring and cross-referencing (HU-002)
- [ ] Agent Routing with speciality/workload/relationship logic (HU-003)
- [ ] Processing endpoints: single lead + batch processing (HU-007)
- [ ] Status tracking (pending/processing/completed/error)
- [ ] Result caching to avoid redundant AI calls
- [ ] Structured JSON output conforming to defined schemas

**Exit Criteria:** All 15 leads processed with correct matching, intelligence, and routing; edge cases handled (L004 spam, L002/L015 duplicate, L013 returning, inactive agent exclusion)

---

### Phase 4: Frontend Dashboard
**Owner:** `/frontend`
**HUs:** HU-006
**Dependencies:** Phase 2 + Phase 3 complete (needs API data)
**Deliverables:**
- [ ] Lead overview table/cards with filters and sorting
- [ ] Lead detail view with AI intelligence, matched listings, and routing
- [ ] Listings view with match scores
- [ ] Agent workload distribution view
- [ ] Sync history log with status indicators
- [ ] Trigger processing (individual + batch) from UI
- [ ] Visual indicators for priority (Hot/Warm/Cold) and flags (spam, duplicate, returning)
- [ ] Responsive, clean, professional design

**Exit Criteria:** Dashboard displays all processed data; user can trigger processing and see real-time results

---

### Phase 5: Integration & Polish
**Owner:** `/orchestrator`
**Dependencies:** Phases 2-4 complete
**Deliverables:**
- [ ] End-to-end flow verified: UI → Backend → AI → Salesforce Sync → UI update
- [ ] Error handling across all layers
- [ ] CORS configuration for frontend-backend communication
- [ ] Loading states and error states in UI
- [ ] Data consistency validation

**Exit Criteria:** System works end-to-end with no broken connections

---

### Phase 6: Quality Assurance
**Owner:** `/qa`
**Dependencies:** Phase 5 complete
**Deliverables:**
- [ ] Backend unit tests (API endpoints, data store, sync operations)
- [ ] AI output validation (schema conformance, reasoning quality)
- [ ] Edge case verification:
  - L004 flagged as spam (suspicious email domain "g1obal")
  - L002/L015 identified as same person (shared phone number)
  - L010/L002 flagged as possible related companies (Nexus Digital vs Nexus Digital Solutions)
  - L013 identified as returning prospect (previous lost opportunity)
  - Mark Davidson (U1c05) excluded from routing (inactive)
  - L007 NOT matched with P006 (pet-friendly conflict)
  - P011 NOT misrepresented as City of London (actually Stratford)
  - P019 correctly used as virtual-only option
- [ ] Frontend component testing
- [ ] Code quality review (clean code, no security vulnerabilities)
- [ ] Performance check (API response times, AI processing times)

**Exit Criteria:** All tests pass; all edge cases handled correctly; code is production-quality

---

### Phase 7: Delivery
**Owner:** `/github-ops`
**Dependencies:** Phase 6 complete
**Deliverables:**
- [ ] Comprehensive README.md with setup instructions
- [ ] Clean commit history with descriptive messages
- [ ] Environment configuration documented (.env.example for API keys)
- [ ] Final push to GitHub
- [ ] Verify repo is accessible and clean

**Exit Criteria:** Repository is ready for review; README enables reviewer to run the system locally

---

## Dependency Graph

```
Phase 1 (Setup)
    │
    ▼
Phase 2 (Backend/Mock SF API)
    │
    ├──────────────┐
    ▼              ▼
Phase 3          Phase 4 can start
(AI Engine)      UI scaffold in parallel
    │              │
    ▼              ▼
Phase 4 (Frontend — needs AI data)
    │
    ▼
Phase 5 (Integration)
    │
    ▼
Phase 6 (QA)
    │
    ▼
Phase 7 (Delivery)
```

## Communication Protocol

- All skills report to `/orchestrator` upon phase completion
- `/orchestrator` validates exit criteria before advancing to next phase
- `/qa` can be invoked at any phase for early validation
- All code, commits, and documentation in **English**
- Orchestrator communicates with the user in **Spanish**
