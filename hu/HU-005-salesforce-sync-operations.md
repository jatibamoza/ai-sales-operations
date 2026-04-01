# HU-005: Salesforce Sync Operations

## User Story
**As a** sales operations system,
**I want** to write AI processing results back to Salesforce records,
**So that** the CRM stays up-to-date and agents can see recommendations in their normal workflow.

## Acceptance Criteria

### Lead Update
- [ ] After AI processing, the Lead record is updated with:
  - Recommended listing IDs (custom field `Recommended_Listings__c`)
  - Assigned agent ID (field `OwnerId`)
  - AI-generated notes (field `Custom_Notes__c`)
  - Lead rating based on AI priority assessment (field `Rating`)
  - Lead status updated to "Working" if currently "New"

### Task Creation
- [ ] A new Task record is created for the assigned agent with:
  - Subject: descriptive next step (e.g., "Follow up with Sarah Mitchell - Vantage Recruitment")
  - Description: AI-generated action items and talking points
  - WhoId: Lead ID
  - OwnerId: Assigned agent ID
  - Priority: Based on lead urgency
  - Status: "Not Started"
  - ActivityDate: Appropriate follow-up date based on urgency

### Opportunity Update
- [ ] If an existing Opportunity is found for the lead's company:
  - Stage is updated (e.g., from "Closed Lost" to "Qualification" for re-engagement)
  - Description is updated with new context
  - Amount is updated if new budget information is available

### Sync History
- [ ] Every write operation is logged with:
  - Timestamp
  - Operation type (CREATE, UPDATE)
  - Object type (Lead, Task, Opportunity)
  - Record ID
  - Fields changed with old and new values
- [ ] Sync history is viewable via the API and Web UI

## Technical Notes
- All sync operations should be atomic per lead (all updates for one lead succeed or fail together)
- The sync should be triggered after AI processing completes for each lead
- Batch processing: ability to process all leads at once or individually
