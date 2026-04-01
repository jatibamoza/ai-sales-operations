"""Mock Salesforce REST API endpoints following SF REST patterns."""

from fastapi import APIRouter, HTTPException, Query, Response
from pydantic import BaseModel

from models.salesforce import LeadUpdate, OpportunityUpdate, TaskCreate
from services.data_store import data_store

router = APIRouter(prefix="/services/data/v59.0", tags=["Salesforce REST API"])

SF_API_VERSION = "59.0"


def _sf_list_response(records: list) -> dict:
    """Standard Salesforce list response format."""
    dicts = [r.model_dump() for r in records]
    return {"totalSize": len(dicts), "done": True, "records": dicts}


def _sf_create_response(record_id: str) -> dict:
    """Standard Salesforce create response format."""
    return {"id": record_id, "success": True, "errors": []}


# --- Lead endpoints ---


@router.get("/sobjects/Lead/")
async def list_leads():
    return _sf_list_response(data_store.get_leads())


@router.get("/sobjects/Lead/{lead_id}")
async def get_lead(lead_id: str):
    lead = data_store.get_lead(lead_id)
    if not lead:
        raise HTTPException(
            status_code=404,
            detail=[{"errorCode": "NOT_FOUND", "message": f"Lead {lead_id} not found"}],
        )
    return lead.model_dump()


@router.patch("/sobjects/Lead/{lead_id}")
async def update_lead(lead_id: str, update: LeadUpdate):
    fields = update.model_dump(exclude_none=True)
    if not fields:
        return Response(status_code=204)

    if not data_store.update_lead(lead_id, fields):
        raise HTTPException(
            status_code=404,
            detail=[{"errorCode": "NOT_FOUND", "message": f"Lead {lead_id} not found"}],
        )
    return Response(status_code=204)


# --- Account endpoints ---


@router.get("/sobjects/Account/")
async def list_accounts():
    return _sf_list_response(data_store.get_accounts())


@router.get("/sobjects/Account/{account_id}")
async def get_account(account_id: str):
    account = data_store.get_account(account_id)
    if not account:
        raise HTTPException(
            status_code=404,
            detail=[{"errorCode": "NOT_FOUND", "message": f"Account {account_id} not found"}],
        )
    return account.model_dump()


# --- Opportunity endpoints ---


@router.get("/sobjects/Opportunity/")
async def list_opportunities():
    return _sf_list_response(data_store.get_opportunities())


@router.get("/sobjects/Opportunity/{opp_id}")
async def get_opportunity(opp_id: str):
    opp = data_store.get_opportunity(opp_id)
    if not opp:
        raise HTTPException(
            status_code=404,
            detail=[{"errorCode": "NOT_FOUND", "message": f"Opportunity {opp_id} not found"}],
        )
    return opp.model_dump()


@router.patch("/sobjects/Opportunity/{opp_id}")
async def update_opportunity(opp_id: str, update: OpportunityUpdate):
    fields = update.model_dump(exclude_none=True)
    if not fields:
        return Response(status_code=204)

    if not data_store.update_opportunity(opp_id, fields):
        raise HTTPException(
            status_code=404,
            detail=[{"errorCode": "NOT_FOUND", "message": f"Opportunity {opp_id} not found"}],
        )
    return Response(status_code=204)


# --- User endpoints ---


@router.get("/sobjects/User/")
async def list_users():
    return _sf_list_response(data_store.get_users())


@router.get("/sobjects/User/{user_id}")
async def get_user(user_id: str):
    user = data_store.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail=[{"errorCode": "NOT_FOUND", "message": f"User {user_id} not found"}],
        )
    return user.model_dump()


# --- Task endpoints ---


@router.get("/sobjects/Task/")
async def list_tasks():
    return _sf_list_response(data_store.get_tasks())


@router.post("/sobjects/Task/", status_code=201)
async def create_task(task_data: TaskCreate):
    task = data_store.create_task(
        subject=task_data.Subject,
        description=task_data.Description,
        who_id=task_data.WhoId,
        owner_id=task_data.OwnerId,
        priority=task_data.Priority,
        status=task_data.Status,
        activity_date=task_data.ActivityDate,
    )
    return _sf_create_response(task.Id)


# --- SOQL Query endpoint ---


class SOQLResponse(BaseModel):
    totalSize: int
    done: bool
    records: list[dict]


@router.get("/query/")
async def soql_query(q: str = Query(..., description="SOQL query string")):
    try:
        records = data_store.query(q)
        return {"totalSize": len(records), "done": True, "records": records}
    except (ValueError, IndexError) as e:
        raise HTTPException(
            status_code=400,
            detail=[{"errorCode": "MALFORMED_QUERY", "message": str(e)}],
        )
