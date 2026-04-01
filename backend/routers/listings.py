"""Listings API endpoints."""

from fastapi import APIRouter, HTTPException

from services.data_store import data_store

router = APIRouter(prefix="/api/listings", tags=["Listings"])


@router.get("/")
async def list_all_listings():
    listings = data_store.get_listings()
    return [l.model_dump() for l in listings]


@router.get("/{listing_id}")
async def get_listing(listing_id: str):
    listing = data_store.get_listing(listing_id)
    if not listing:
        raise HTTPException(status_code=404, detail=f"Listing {listing_id} not found")
    return listing.model_dump()
