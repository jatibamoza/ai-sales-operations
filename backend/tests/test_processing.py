"""Tests for AI processing endpoints and model validation."""

import pytest
from models.ai_results import (
    IntelligenceResult,
    MatchResult,
    ProcessingResult,
    RoutingResult,
)


# --- Endpoint tests ---


@pytest.mark.anyio
async def test_processing_status_initial(client):
    """All leads should show a status (pending or completed from earlier tests)."""
    r = await client.get("/api/process/status")
    assert r.status_code == 200
    statuses = r.json()
    assert len(statuses) == 15
    for lead_id, status in statuses.items():
        assert status in ("pending", "processing", "completed", "error")


@pytest.mark.anyio
async def test_process_nonexistent_lead(client):
    r = await client.post("/api/process/lead/INVALID")
    assert r.status_code == 404


@pytest.mark.anyio
async def test_results_nonexistent_lead(client):
    r = await client.get("/api/process/results/NONEXISTENT")
    assert r.status_code == 404


# --- Model validation tests ---


def test_processing_result_minimal():
    result = ProcessingResult(lead_id="L001", status="pending")
    assert result.lead_id == "L001"
    assert result.status == "pending"
    assert result.intelligence is None
    assert result.matches == []
    assert result.routing is None


def test_processing_result_full():
    result = ProcessingResult(
        lead_id="L001",
        status="completed",
        intelligence=IntelligenceResult(
            priority="Hot",
            priority_reasoning="High urgency, Series B funded",
            budget_estimate="£600-700/desk/month",
            urgency="Immediate",
            insights=["Lease expiring in 3 weeks", "Series B funded"],
            flags=["urgent"],
            recommended_actions=["Call within 24 hours"],
            cross_references=["Existing Account: Nexus Digital Solutions"],
        ),
        matches=[
            MatchResult(
                listing_id="P001",
                listing_name="One Canada Square",
                score=92.0,
                reasoning="Good fit for tech company in Canary Wharf",
            ),
        ],
        routing=RoutingResult(
            agent_id="0055g00000U1c01",
            agent_name="Sarah Palmer",
            reasoning="Tech speciality match",
            confidence=0.95,
        ),
        processed_at="2026-04-01T12:00:00",
    )
    assert result.status == "completed"
    assert result.intelligence.priority == "Hot"
    assert len(result.matches) == 1
    assert result.matches[0].score == 92.0
    assert result.routing.agent_name == "Sarah Palmer"


def test_intelligence_result_validation():
    intel = IntelligenceResult(
        priority="Warm",
        priority_reasoning="Good potential but not urgent",
        urgency="Medium-term",
        insights=["Growing company", "Flexible on location"],
        flags=["referred"],
        recommended_actions=["Schedule discovery call"],
        cross_references=[],
    )
    assert intel.priority == "Warm"
    assert intel.budget_estimate is None
    assert len(intel.flags) == 1


def test_match_result_validation():
    match = MatchResult(
        listing_id="P004",
        listing_name="Mayfair House",
        score=95.0,
        reasoning="Ultra-premium Mayfair address matches client requirements",
    )
    assert match.score == 95.0
    assert match.listing_id == "P004"


def test_routing_result_validation():
    routing = RoutingResult(
        agent_id="0055g00000U1c02",
        agent_name="Tom Richards",
        reasoning="Financial Services speciality",
        confidence=0.88,
    )
    assert routing.confidence == 0.88
    assert routing.agent_name == "Tom Richards"


def test_processing_result_with_error():
    result = ProcessingResult(
        lead_id="L004",
        status="error",
        error="API key not configured",
    )
    assert result.status == "error"
    assert result.error is not None
    assert result.intelligence is None
