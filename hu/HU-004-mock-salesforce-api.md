# HU-004: Mock Salesforce REST API

## User Story
**As a** developer,
**I want** a mock Salesforce REST API that mimics real Salesforce patterns,
**So that** the system can read and write Salesforce data as if connected to a real org.

## Acceptance Criteria

- [ ] API follows Salesforce REST API URL patterns (`/services/data/vXX.0/sobjects/{Object}/`)
- [ ] Supports GET operations to retrieve Leads, Accounts, Opportunities, Users
- [ ] Supports PATCH operations to update existing records (Lead, Opportunity)
- [ ] Supports POST operations to create new records (Task)
- [ ] Supports SOQL-style query endpoint (`/services/data/vXX.0/query/?q=...`)
- [ ] Returns Salesforce-style response format (with `id`, `success`, `errors` fields)
- [ ] Data is loaded from JSON files on startup and persisted in memory
- [ ] All write operations are logged to a sync history

## API Endpoints

### Read Operations
```
GET /services/data/v59.0/sobjects/Lead/
GET /services/data/v59.0/sobjects/Lead/{id}
GET /services/data/v59.0/sobjects/Account/
GET /services/data/v59.0/sobjects/Account/{id}
GET /services/data/v59.0/sobjects/Opportunity/
GET /services/data/v59.0/sobjects/Opportunity/{id}
GET /services/data/v59.0/sobjects/User/
GET /services/data/v59.0/sobjects/Task/
GET /services/data/v59.0/query/?q=SELECT...
```

### Write Operations
```
PATCH /services/data/v59.0/sobjects/Lead/{id}
PATCH /services/data/v59.0/sobjects/Opportunity/{id}
POST  /services/data/v59.0/sobjects/Task/
```

### Custom Endpoints
```
GET /api/sync-history              # View all sync operations log
GET /api/sync-history/{lead_id}    # View sync operations for a specific lead
```

## Technical Notes
- Built with FastAPI
- Data stored in-memory (loaded from JSON files at startup)
- Salesforce API version: v59.0
- Response format must match SF conventions (201 for creates, 204 for updates)
- Sync history stores: timestamp, operation type, object type, record ID, fields changed, previous values
