"""AI processing API endpoints. Pipeline implementation added in Phase 3."""

from fastapi import APIRouter, HTTPException

from services.data_store import data_store

router = APIRouter(prefix="/api/process", tags=["AI Processing"])


@router.post("/lead/{lead_id}")
async def process_lead(lead_id: str):
    lead = data_store.get_lead(lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail=f"Lead {lead_id} not found")
    # AI processing pipeline will be implemented in Phase 3
    return {"message": f"Processing for lead {lead_id} not yet implemented", "lead_id": lead_id}


@router.post("/all")
async def process_all():
    leads = data_store.get_leads()
    return {"message": "Batch processing not yet implemented", "total_leads": len(leads)}


@router.get("/status")
async def processing_status():
    leads = data_store.get_leads()
    results = data_store.get_all_processing_results()
    statuses = {}
    for lead in leads:
        result = results.get(lead.Id)
        statuses[lead.Id] = result.status if result else "pending"
    return statuses


@router.get("/results/{lead_id}")
async def get_processing_results(lead_id: str):
    result = data_store.get_processing_result(lead_id)
    if not result:
        raise HTTPException(status_code=404, detail=f"No processing results for lead {lead_id}")
    return result.model_dump()
