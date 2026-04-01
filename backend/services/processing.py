"""AI processing pipeline: Intelligence -> Matching -> Routing -> Sync."""

import logging
from datetime import datetime, timedelta

from models.ai_results import ProcessingResult
from services.data_store import data_store
from services.intelligence import analyse_lead
from services.matching import match_lead
from services.routing import route_lead

logger = logging.getLogger(__name__)


def _get_context() -> dict:
    """Load all data context needed for AI processing."""
    return {
        "leads": [l.model_dump() for l in data_store.get_leads()],
        "listings": [l.model_dump() for l in data_store.get_listings()],
        "accounts": [a.model_dump() for a in data_store.get_accounts()],
        "opportunities": [o.model_dump() for o in data_store.get_opportunities()],
        "users": [u.model_dump() for u in data_store.get_users()],
    }


def _compute_workload(processed_leads: dict[str, ProcessingResult]) -> dict[str, int]:
    """Count how many leads each agent has been assigned so far."""
    counts: dict[str, int] = {}
    for user in data_store.get_users():
        if user.IsActive:
            counts[user.Id] = 0
    for result in processed_leads.values():
        if result.routing and result.routing.agent_id in counts:
            counts[result.routing.agent_id] += 1
    return counts


def _find_opportunity_for_lead(lead_data: dict, accounts: list[dict],
                                opportunities: list[dict]) -> dict | None:
    """Find an existing Opportunity linked to the lead's company via an Account."""
    company = lead_data.get("Company", "").lower()
    for account in accounts:
        if account["Name"].lower() in company or company in account["Name"].lower():
            for opp in opportunities:
                if opp["AccountId"] == account["Id"]:
                    return opp
    return None


def _sync_results(lead_id: str, result: ProcessingResult, context: dict):
    """Sync AI processing results back to mock Salesforce data."""
    lead_data = next((l for l in context["leads"] if l["Id"] == lead_id), None)
    if not lead_data:
        return

    # 1. Update Lead record
    lead_updates: dict = {}

    if result.intelligence:
        lead_updates["Rating"] = result.intelligence.priority
        notes_parts = []
        if result.intelligence.insights:
            notes_parts.append("AI Insights: " + "; ".join(result.intelligence.insights[:3]))
        if result.intelligence.flags:
            notes_parts.append("Flags: " + ", ".join(result.intelligence.flags))
        if notes_parts:
            existing_notes = lead_data.get("Custom_Notes__c", "")
            ai_notes = " | ".join(notes_parts)
            lead_updates["Custom_Notes__c"] = f"{existing_notes} [AI] {ai_notes}" if existing_notes else f"[AI] {ai_notes}"

    if result.matches:
        listing_ids = ",".join(m.listing_id for m in result.matches[:5])
        lead_updates["Recommended_Listings__c"] = listing_ids

    if result.routing:
        lead_updates["OwnerId"] = result.routing.agent_id

    if lead_data.get("Status") == "New":
        lead_updates["Status"] = "Working"

    if lead_updates:
        data_store.update_lead(lead_id, lead_updates, sync_lead_id=lead_id)

    # 2. Create Task for assigned agent
    if result.routing:
        urgency = "Normal"
        days_offset = 3
        if result.intelligence:
            if result.intelligence.urgency == "Immediate":
                urgency = "High"
                days_offset = 1
            elif result.intelligence.urgency == "Short-term":
                urgency = "High"
                days_offset = 2
            elif result.intelligence.priority == "Hot":
                urgency = "High"
                days_offset = 1

        contact_name = f"{lead_data.get('FirstName', '') or ''} {lead_data['LastName']}".strip()
        company = lead_data["Company"]

        description_parts = []
        if result.intelligence and result.intelligence.recommended_actions:
            description_parts.append("Recommended actions:")
            for action in result.intelligence.recommended_actions:
                description_parts.append(f"- {action}")
        if result.matches:
            description_parts.append(f"\nTop matched listings: {', '.join(m.listing_name for m in result.matches[:3])}")
        if result.intelligence and result.intelligence.flags:
            description_parts.append(f"\nFlags: {', '.join(result.intelligence.flags)}")

        activity_date = (datetime.utcnow() + timedelta(days=days_offset)).strftime("%Y-%m-%d")

        data_store.create_task(
            subject=f"Follow up with {contact_name} - {company}",
            description="\n".join(description_parts) if description_parts else f"Follow up with {contact_name} at {company}",
            who_id=lead_id,
            owner_id=result.routing.agent_id,
            priority=urgency,
            activity_date=activity_date,
        )

    # 3. Update Opportunity if exists
    opp = _find_opportunity_for_lead(lead_data, context["accounts"], context["opportunities"])
    if opp:
        opp_updates: dict = {}
        if opp["StageName"] == "Closed Lost":
            opp_updates["StageName"] = "Qualification"
            opp_updates["Description"] = f"{opp['Description']} | Re-engaged: Lead {lead_id} submitted new enquiry."
        elif opp["StageName"] == "Prospecting":
            opp_updates["Description"] = f"{opp['Description']} | AI processed: new matching and routing applied."

        if result.routing:
            active_owner = data_store.get_user(opp["OwnerId"])
            if not active_owner or not active_owner.IsActive:
                opp_updates["OwnerId"] = result.routing.agent_id
                opp_updates["Owner_Name__c"] = result.routing.agent_name

        if opp_updates:
            data_store.update_opportunity(opp["Id"], opp_updates, sync_lead_id=lead_id)


async def process_single_lead(lead_id: str) -> ProcessingResult:
    """Process a single lead through the full AI pipeline."""
    # Check cache
    cached = data_store.get_processing_result(lead_id)
    if cached and cached.status == "completed":
        return cached

    lead = data_store.get_lead(lead_id)
    if not lead:
        return ProcessingResult(lead_id=lead_id, status="error", error=f"Lead {lead_id} not found")

    # Mark as processing
    result = ProcessingResult(lead_id=lead_id, status="processing")
    data_store.set_processing_result(lead_id, result)

    context = _get_context()
    lead_data = lead.model_dump()

    try:
        # Step 1: Intelligence
        logger.info("Step 1/3: Intelligence for %s", lead_id)
        intelligence = await analyse_lead(
            lead_data=lead_data,
            all_leads=context["leads"],
            accounts=context["accounts"],
            opportunities=context["opportunities"],
            users=context["users"],
        )

        # Step 2: Matching (skip for spam)
        matches = []
        is_spam = "spam" in [f.lower() for f in intelligence.flags]
        if not is_spam:
            logger.info("Step 2/3: Matching for %s", lead_id)
            matches = await match_lead(
                lead_data=lead_data,
                listings=context["listings"],
                intelligence_flags=intelligence.flags,
            )
        else:
            logger.info("Step 2/3: Skipping matching for %s (spam)", lead_id)

        # Step 3: Routing
        logger.info("Step 3/3: Routing for %s", lead_id)
        workload = _compute_workload(data_store.get_all_processing_results())
        routing = await route_lead(
            lead_data=lead_data,
            users=context["users"],
            accounts=context["accounts"],
            intelligence_flags=intelligence.flags,
            current_workload=workload,
        )

        result = ProcessingResult(
            lead_id=lead_id,
            status="completed",
            intelligence=intelligence,
            matches=matches,
            routing=routing,
            processed_at=datetime.utcnow().isoformat(),
        )
        data_store.set_processing_result(lead_id, result)

        # Step 4: Sync to Salesforce
        _sync_results(lead_id, result, context)
        logger.info("Completed processing for %s", lead_id)

    except Exception as e:
        logger.error("Error processing lead %s: %s", lead_id, str(e))
        result = ProcessingResult(
            lead_id=lead_id,
            status="error",
            error=str(e),
            processed_at=datetime.utcnow().isoformat(),
        )
        data_store.set_processing_result(lead_id, result)

    return result


async def process_all_leads() -> list[ProcessingResult]:
    """Process all leads through the AI pipeline sequentially."""
    leads = data_store.get_leads()
    results = []

    for lead in leads:
        result = await process_single_lead(lead.Id)
        results.append(result)

    return results
