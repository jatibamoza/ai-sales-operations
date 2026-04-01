"""Tests for the in-memory DataStore."""

from services.data_store import data_store


def test_leads_loaded():
    assert len(data_store.get_leads()) == 15


def test_accounts_loaded():
    assert len(data_store.get_accounts()) == 3


def test_opportunities_loaded():
    assert len(data_store.get_opportunities()) == 2


def test_users_loaded():
    assert len(data_store.get_users()) == 5


def test_listings_loaded():
    assert len(data_store.get_listings()) == 20


def test_get_lead_by_id():
    lead = data_store.get_lead("00Q5g00000L1a02")
    assert lead is not None
    assert lead.Company == "Nexus Digital Solutions"


def test_get_lead_invalid_id():
    assert data_store.get_lead("INVALID") is None


def test_get_account_by_id():
    account = data_store.get_account("0015g00000A1b01")
    assert account is not None
    assert account.Name == "Apex Partners"


def test_get_opportunity_by_id():
    opp = data_store.get_opportunity("0065g00000O1d01")
    assert opp is not None
    assert opp.StageName in ("Closed Lost", "Qualification")  # May be updated by earlier tests


def test_get_user_by_id():
    user = data_store.get_user("0055g00000U1c01")
    assert user is not None
    assert user.Name == "Sarah Palmer"


def test_get_listing_by_id():
    listing = data_store.get_listing("P001")
    assert listing is not None
    assert listing.building == "One Canada Square"


def test_update_lead_returns_true():
    result = data_store.update_lead("00Q5g00000L1a09", {"Industry": "Transport"}, log_sync=False)
    assert result is True
    assert data_store.get_lead("00Q5g00000L1a09").Industry == "Transport"


def test_update_lead_invalid_returns_false():
    result = data_store.update_lead("INVALID", {"Rating": "Hot"}, log_sync=False)
    assert result is False


def test_create_task_generates_id():
    task = data_store.create_task(
        subject="Test task",
        description="Test",
        who_id="00Q5g00000L1a01",
        owner_id="0055g00000U1c01",
        activity_date="2026-04-10",
        log_sync=False,
    )
    assert task.Id.startswith("00T5g00000T")
    assert task.Subject == "Test task"


def test_query_select_from():
    records = data_store.query("SELECT Id, Company FROM Lead")
    assert len(records) == 15
    assert "Id" in records[0]
    assert "Company" in records[0]


def test_query_with_where():
    records = data_store.query("SELECT Id FROM User WHERE IsActive = True")
    assert len(records) == 4  # 4 active users


def test_lead_ids_unique():
    leads = data_store.get_leads()
    ids = [l.Id for l in leads]
    assert len(ids) == len(set(ids))


def test_listing_ids_unique():
    listings = data_store.get_listings()
    ids = [l.id for l in listings]
    assert len(ids) == len(set(ids))


def test_account_references_valid():
    """Opportunity AccountIds should reference existing Accounts."""
    account_ids = {a.Id for a in data_store.get_accounts()}
    for opp in data_store.get_opportunities():
        assert opp.AccountId in account_ids, f"Opportunity {opp.Id} references missing Account {opp.AccountId}"


def test_user_references_valid():
    """Owner IDs in Accounts should reference existing Users."""
    user_ids = {u.Id for u in data_store.get_users()}
    for account in data_store.get_accounts():
        assert account.OwnerId in user_ids, f"Account {account.Id} references missing User {account.OwnerId}"
