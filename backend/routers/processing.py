"""AI processing API endpoints."""

from fastapi import APIRouter, HTTPException

from services.data_store import data_store
from services.processing import process_all_leads, process_single_lead

router = APIRouter(prefix="/api/process", tags=["AI Processing"])


@router.post("/lead/{lead_id}")
async def process_lead(lead_id: str):
    lead = data_store.get_lead(lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail=f"Lead {lead_id} not found")

    result = await process_single_lead(lead_id)
    return result.model_dump()


@router.post("/all")
async def process_all():
    results = await process_all_leads()
    return {
        "total": len(results),
        "completed": sum(1 for r in results if r.status == "completed"),
        "errors": sum(1 for r in results if r.status == "error"),
        "results": [r.model_dump() for r in results],
    }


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
