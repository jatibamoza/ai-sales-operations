"""Tests for the Mock Salesforce REST API endpoints."""

import pytest


@pytest.mark.anyio
async def test_health_check(client):
    r = await client.get("/health")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "healthy"
    assert data["service"] == "ai-sales-operations"
    assert "ai_configured" in data


# --- Lead endpoints ---


@pytest.mark.anyio
async def test_list_leads(client):
    r = await client.get("/services/data/v59.0/sobjects/Lead/")
    assert r.status_code == 200
    data = r.json()
    assert data["totalSize"] == 15
    assert data["done"] is True
    assert len(data["records"]) == 15


@pytest.mark.anyio
async def test_list_leads_response_format(client):
    r = await client.get("/services/data/v59.0/sobjects/Lead/")
    data = r.json()
    assert "totalSize" in data
    assert "done" in data
    assert "records" in data
    record = data["records"][0]
    assert "Id" in record
    assert "Company" in record
    assert "Email" in record


@pytest.mark.anyio
async def test_get_single_lead(client):
    r = await client.get("/services/data/v59.0/sobjects/Lead/00Q5g00000L1a01")
    assert r.status_code == 200
    data = r.json()
    assert data["Id"] == "00Q5g00000L1a01"
    assert data["Company"] == "Vantage Recruitment"
    assert data["LastName"] == "Mitchell"


@pytest.mark.anyio
async def test_get_nonexistent_lead(client):
    r = await client.get("/services/data/v59.0/sobjects/Lead/INVALID")
    assert r.status_code == 404


@pytest.mark.anyio
async def test_patch_lead(client):
    r = await client.patch(
        "/services/data/v59.0/sobjects/Lead/00Q5g00000L1a01",
        json={"Rating": "Hot"},
    )
    assert r.status_code == 204

    # Verify update took effect
    r = await client.get("/services/data/v59.0/sobjects/Lead/00Q5g00000L1a01")
    assert r.json()["Rating"] == "Hot"


@pytest.mark.anyio
async def test_patch_nonexistent_lead(client):
    r = await client.patch(
        "/services/data/v59.0/sobjects/Lead/INVALID",
        json={"Rating": "Hot"},
    )
    assert r.status_code == 404


# --- Account endpoints ---


@pytest.mark.anyio
async def test_list_accounts(client):
    r = await client.get("/services/data/v59.0/sobjects/Account/")
    assert r.status_code == 200
    data = r.json()
    assert data["totalSize"] == 3
    assert len(data["records"]) == 3


@pytest.mark.anyio
async def test_get_single_account(client):
    r = await client.get("/services/data/v59.0/sobjects/Account/0015g00000A1b01")
    assert r.status_code == 200
    assert r.json()["Name"] == "Apex Partners"


@pytest.mark.anyio
async def test_get_nonexistent_account(client):
    r = await client.get("/services/data/v59.0/sobjects/Account/INVALID")
    assert r.status_code == 404


# --- Opportunity endpoints ---


@pytest.mark.anyio
async def test_list_opportunities(client):
    r = await client.get("/services/data/v59.0/sobjects/Opportunity/")
    assert r.status_code == 200
    assert r.json()["totalSize"] == 2


@pytest.mark.anyio
async def test_patch_opportunity(client):
    r = await client.patch(
        "/services/data/v59.0/sobjects/Opportunity/0065g00000O1d01",
        json={"StageName": "Qualification"},
    )
    assert r.status_code == 204


@pytest.mark.anyio
async def test_patch_nonexistent_opportunity(client):
    r = await client.patch(
        "/services/data/v59.0/sobjects/Opportunity/INVALID",
        json={"StageName": "Closed Won"},
    )
    assert r.status_code == 404


# --- User endpoints ---


@pytest.mark.anyio
async def test_list_users(client):
    r = await client.get("/services/data/v59.0/sobjects/User/")
    assert r.status_code == 200
    assert r.json()["totalSize"] == 5


@pytest.mark.anyio
async def test_get_single_user(client):
    r = await client.get("/services/data/v59.0/sobjects/User/0055g00000U1c01")
    assert r.status_code == 200
    assert r.json()["Name"] == "Sarah Palmer"


# --- Task endpoints ---


@pytest.mark.anyio
async def test_create_task(client):
    r = await client.post(
        "/services/data/v59.0/sobjects/Task/",
        json={
            "Subject": "Test follow-up",
            "Description": "Test description",
            "WhoId": "00Q5g00000L1a01",
            "OwnerId": "0055g00000U1c01",
            "Priority": "High",
            "Status": "Not Started",
            "ActivityDate": "2026-04-10",
        },
    )
    assert r.status_code == 201
    data = r.json()
    assert data["success"] is True
    assert "id" in data
    assert data["errors"] == []


@pytest.mark.anyio
async def test_list_tasks_after_creation(client):
    r = await client.get("/services/data/v59.0/sobjects/Task/")
    assert r.status_code == 200
    assert r.json()["totalSize"] > 0


# --- SOQL Query ---


@pytest.mark.anyio
async def test_soql_query_all_leads(client):
    r = await client.get(
        "/services/data/v59.0/query/",
        params={"q": "SELECT Id,Company FROM Lead"},
    )
    assert r.status_code == 200
    data = r.json()
    assert data["totalSize"] == 15
    assert "Id" in data["records"][0]
    assert "Company" in data["records"][0]


@pytest.mark.anyio
async def test_soql_query_with_where(client):
    r = await client.get(
        "/services/data/v59.0/query/",
        params={"q": "SELECT Id FROM Lead WHERE Status = 'Working'"},
    )
    assert r.status_code == 200
    # L002, L005, L008 are Working (L001 was patched to Working in earlier tests potentially)
    assert r.json()["totalSize"] >= 3


# --- Listings ---


@pytest.mark.anyio
async def test_list_all_listings(client):
    r = await client.get("/api/listings/")
    assert r.status_code == 200
    assert len(r.json()) == 20


@pytest.mark.anyio
async def test_get_single_listing(client):
    r = await client.get("/api/listings/P001")
    assert r.status_code == 200
    data = r.json()
    assert data["building"] == "One Canada Square"
    assert data["area"] == "Canary Wharf"


@pytest.mark.anyio
async def test_get_nonexistent_listing(client):
    r = await client.get("/api/listings/INVALID")
    assert r.status_code == 404
