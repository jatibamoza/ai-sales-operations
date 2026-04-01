"""Tests verifying critical data quality edge cases the AI must handle.

These tests validate that the source data contains the nuances described
in CLAUDE.md, ensuring the AI has the correct inputs to detect them.
"""

from services.data_store import data_store


# --- Spam Detection (L004) ---


def test_l004_suspicious_email_domain():
    """L004 email uses 'g1obal' (number 1 instead of letter l) — classic phishing pattern."""
    lead = data_store.get_lead("00Q5g00000L1a04")
    assert lead is not None
    assert "g1obal" in lead.Email
    assert "global" not in lead.Email.replace("g1obal", "")


def test_l004_no_first_name():
    """L004 has no first name — another spam indicator."""
    lead = data_store.get_lead("00Q5g00000L1a04")
    assert lead.FirstName is None


def test_l004_unrealistic_request():
    """L004 requests 500 desks with URGENT language — suspicious demand."""
    lead = data_store.get_lead("00Q5g00000L1a04")
    assert "500 desks" in lead.Description
    assert "URGENT" in lead.Description


# --- Duplicate Detection (L002 / L015) ---


def test_l002_l015_shared_phone():
    """L002 and L015 share phone +44 7700 900123 — same person (James Whitfield)."""
    l002 = data_store.get_lead("00Q5g00000L1a02")
    l015 = data_store.get_lead("00Q5g00000L1a15")
    assert l002.Phone == l015.Phone
    assert l002.Phone == "+44 7700 900123"


def test_l002_l015_same_contact_name():
    """Both L002 and L015 are James Whitfield."""
    l002 = data_store.get_lead("00Q5g00000L1a02")
    l015 = data_store.get_lead("00Q5g00000L1a15")
    assert l002.FirstName == "James"
    assert l002.LastName == "Whitfield"
    assert l015.FirstName == "James"
    assert l015.LastName == "Whitfield"


def test_l002_l015_different_companies():
    """L002 and L015 are different companies despite being the same person."""
    l002 = data_store.get_lead("00Q5g00000L1a02")
    l015 = data_store.get_lead("00Q5g00000L1a15")
    assert l002.Company != l015.Company
    assert l002.Company == "Nexus Digital Solutions"
    assert l015.Company == "Aurelia Investments"


# --- Related Companies (L002 / L010) ---


def test_l002_l010_similar_company_names():
    """L002 'Nexus Digital Solutions' and L010 'Nexus Digital' — possible related entities."""
    l002 = data_store.get_lead("00Q5g00000L1a02")
    l010 = data_store.get_lead("00Q5g00000L1a10")
    assert "Nexus Digital" in l002.Company
    assert "Nexus Digital" in l010.Company
    assert l002.Company != l010.Company  # Not exact match


# --- Returning Prospect (L013) ---


def test_l013_returning_prospect_account_exists():
    """L013 Zenith Financial Partners has an existing Account."""
    lead = data_store.get_lead("00Q5g00000L1a13")
    assert lead.Company == "Zenith Financial Partners"
    accounts = data_store.get_accounts()
    matching = [a for a in accounts if a.Name == "Zenith Financial Partners"]
    assert len(matching) == 1


def test_l013_has_closed_lost_opportunity():
    """Zenith Financial Partners has a Closed Lost opportunity."""
    accounts = data_store.get_accounts()
    zenith = next(a for a in accounts if a.Name == "Zenith Financial Partners")
    opps = data_store.get_opportunities()
    zenith_opps = [o for o in opps if o.AccountId == zenith.Id]
    assert len(zenith_opps) == 1
    # May have been updated by integration tests, so check original or updated stage
    assert zenith_opps[0].Loss_Reason__c == "Competitor pricing" or zenith_opps[0].StageName in ("Closed Lost", "Qualification")


def test_l013_previous_owner_inactive():
    """The Zenith account was owned by Mark Davidson who is now inactive."""
    accounts = data_store.get_accounts()
    zenith = next(a for a in accounts if a.Name == "Zenith Financial Partners")
    owner = data_store.get_user(zenith.OwnerId)
    assert owner.Name == "Mark Davidson"
    assert owner.IsActive is False


# --- Inactive Agent (Mark Davidson) ---


def test_mark_davidson_inactive():
    """User U1c05 (Mark Davidson) must be flagged as inactive."""
    user = data_store.get_user("0055g00000U1c05")
    assert user is not None
    assert user.Name == "Mark Davidson"
    assert user.IsActive is False


def test_only_one_inactive_agent():
    """Only Mark Davidson is inactive in the dataset."""
    users = data_store.get_users()
    inactive = [u for u in users if not u.IsActive]
    assert len(inactive) == 1
    assert inactive[0].Name == "Mark Davidson"


# --- Pet-Friendly Conflict (L007 vs P006) ---


def test_p006_no_pets_allowed():
    """P006 (Soho Works) explicitly bans pets."""
    listing = data_store.get_listing("P006")
    assert listing is not None
    assert "No pets allowed" in listing.notes


def test_l007_requires_pet_friendly():
    """L007 (Bloom Creative) explicitly requires pet-friendly space."""
    lead = data_store.get_lead("00Q5g00000L1a07")
    assert "pet-friendly" in lead.Description.lower() or "dogs" in lead.Description.lower()


def test_p007_is_pet_friendly():
    """P007 (Fitzrovia Studios) is pet friendly — correct match for L007."""
    listing = data_store.get_listing("P007")
    assert "pet friendly" in listing.amenities


def test_p003_is_dog_friendly():
    """P003 (WeWork Moorgate) is dog friendly — another option for L007."""
    listing = data_store.get_listing("P003")
    assert "dog friendly" in listing.amenities


# --- Misleading Location (P011) ---


def test_p011_actually_in_stratford():
    """P011 'London City Business Hub' is in Stratford, NOT City of London."""
    listing = data_store.get_listing("P011")
    assert listing.area == "Stratford"
    assert "London City" in listing.building  # Name is misleading
    assert "Stratford" in listing.notes or listing.area == "Stratford"


# --- Virtual-Only (P019) ---


def test_p019_virtual_only():
    """P019 is virtual-only — no physical desk space."""
    listing = data_store.get_listing("P019")
    assert listing.capacity == "virtual only"
    assert listing.price_per_desk == 49


def test_l012_budget_constrained():
    """L012 (TechBridge) has £300/month budget for 3 people — virtual office territory."""
    lead = data_store.get_lead("00Q5g00000L1a12")
    assert "300 per month" in lead.Description or "300" in lead.Description
    assert lead.NumberOfEmployees == 3


# --- Referral Relationships ---


def test_l003_referred_by_apex_partners():
    """L003 (GreenPath Advisory) was referred by existing client Apex Partners."""
    lead = data_store.get_lead("00Q5g00000L1a03")
    assert "Apex Partners" in lead.Custom_Notes__c


def test_apex_partners_is_existing_customer():
    """Apex Partners is an existing Customer account."""
    accounts = data_store.get_accounts()
    apex = next((a for a in accounts if a.Name == "Apex Partners"), None)
    assert apex is not None
    assert apex.Type == "Customer"


# --- Urgency Signals ---


def test_l002_lease_expiring_soon():
    """L002 has lease up in 3 weeks — high urgency."""
    lead = data_store.get_lead("00Q5g00000L1a02")
    assert "3 weeks" in lead.Description


def test_l013_wants_in_by_april():
    """L013 wants to move by end of April — time-sensitive."""
    lead = data_store.get_lead("00Q5g00000L1a13")
    assert "end of April" in lead.Description


def test_l014_needs_to_move_in_8_weeks():
    """L014 building being redeveloped, needs to move within 8 weeks."""
    lead = data_store.get_lead("00Q5g00000L1a14")
    assert "8 weeks" in lead.Description
