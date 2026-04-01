"""Sync history API endpoints."""

from fastapi import APIRouter

from services.data_store import data_store

router = APIRouter(prefix="/api/sync-history", tags=["Sync History"])


@router.get("/")
async def get_sync_history():
    entries = data_store.get_sync_history()
    return [e.model_dump() for e in entries]


@router.get("/{lead_id}")
async def get_sync_history_for_lead(lead_id: str):
    entries = data_store.get_sync_history_for_lead(lead_id)
    return [e.model_dump() for e in entries]
