# HU-007: AI Processing Engine

## User Story
**As a** system component,
**I want** a centralised AI processing engine that orchestrates all intelligence operations,
**So that** lead matching, intelligence, and routing are generated consistently and efficiently.

## Acceptance Criteria

- [ ] Single endpoint to trigger AI processing for one or all leads
- [ ] Processing pipeline: Intelligence → Matching → Routing → Sync (in order)
- [ ] Uses Claude API (Anthropic SDK) for all AI operations
- [ ] Structured output: AI returns JSON conforming to defined schemas
- [ ] Error handling: graceful degradation if AI call fails for a specific lead
- [ ] Processing status tracking (pending, processing, completed, error)
- [ ] Results are cached/stored so the UI doesn't re-trigger AI calls unnecessarily

## API Endpoints
```
POST /api/process/lead/{lead_id}    # Process a single lead
POST /api/process/all               # Process all leads
GET  /api/process/status             # Get processing status for all leads
GET  /api/process/results/{lead_id}  # Get AI results for a specific lead
```

## AI Prompt Strategy
- Provide full context in each call: lead data, all listings, accounts, opportunities, users
- Use structured output (JSON mode) for consistent parsing
- Include data quality checks in the prompt (flag spam, duplicates, anomalies)

## Technical Notes
- Use `anthropic` Python SDK
- Model: claude-sonnet-4-6 (balance of quality and speed)
- Implement rate limiting awareness for API calls
- Store results in memory alongside the mock SF data
