"""Tests for sync history tracking and endpoints."""

import pytest


@pytest.mark.anyio
async def test_sync_history_logged_on_lead_update(client):
    """PATCH a lead should create a sync history entry."""
    # Get initial sync count
    r = await client.get("/api/sync-history/")
    initial_count = len(r.json())

    # Update a lead
    await client.patch(
        "/services/data/v59.0/sobjects/Lead/00Q5g00000L1a03",
        json={"Rating": "Warm"},
    )

    # Verify new entry
    r = await client.get("/api/sync-history/")
    entries = r.json()
    assert len(entries) > initial_count

    latest = entries[-1]
    assert latest["operation"] == "UPDATE"
    assert latest["object_type"] == "Lead"
    assert latest["record_id"] == "00Q5g00000L1a03"


@pytest.mark.anyio
async def test_sync_history_logged_on_task_create(client):
    """POST a task should create a sync history entry with operation=CREATE."""
    r = await client.get("/api/sync-history/")
    initial_count = len(r.json())

    await client.post(
        "/services/data/v59.0/sobjects/Task/",
        json={
            "Subject": "Sync test task",
            "Description": "Testing sync",
            "WhoId": "00Q5g00000L1a05",
            "OwnerId": "0055g00000U1c02",
            "Priority": "Normal",
            "Status": "Not Started",
            "ActivityDate": "2026-04-15",
        },
    )

    r = await client.get("/api/sync-history/")
    entries = r.json()
    assert len(entries) > initial_count

    latest = entries[-1]
    assert latest["operation"] == "CREATE"
    assert latest["object_type"] == "Task"
    assert latest["lead_id"] == "00Q5g00000L1a05"


@pytest.mark.anyio
async def test_sync_history_contains_field_changes(client):
    """Sync entry should record old and new values for changed fields."""
    await client.patch(
        "/services/data/v59.0/sobjects/Lead/00Q5g00000L1a06",
        json={"Industry": "Banking"},
    )

    r = await client.get("/api/sync-history/00Q5g00000L1a06")
    entries = r.json()
    assert len(entries) > 0

    entry = entries[-1]
    assert "fields_changed" in entry
    assert "Industry" in entry["fields_changed"]
    change = entry["fields_changed"]["Industry"]
    assert change["new_value"] == "Banking"
    assert "old_value" in change


@pytest.mark.anyio
async def test_sync_history_filter_by_lead(client):
    """GET /api/sync-history/{lead_id} should only return entries for that lead."""
    r = await client.get("/api/sync-history/00Q5g00000L1a03")
    entries = r.json()
    for entry in entries:
        assert entry["lead_id"] == "00Q5g00000L1a03"


@pytest.mark.anyio
async def test_sync_entry_structure(client):
    """Each sync entry should have all required fields."""
    r = await client.get("/api/sync-history/")
    entries = r.json()
    if entries:
        entry = entries[0]
        assert "id" in entry
        assert "timestamp" in entry
        assert "operation" in entry
        assert "object_type" in entry
        assert "record_id" in entry
        assert "lead_id" in entry
        assert "fields_changed" in entry
