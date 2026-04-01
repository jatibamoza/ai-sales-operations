"""Pydantic models for AI processing results."""

from typing import Optional

from pydantic import BaseModel


class MatchResult(BaseModel):
    listing_id: str
    listing_name: str
    score: float
    reasoning: str


class IntelligenceResult(BaseModel):
    priority: str  # Hot, Warm, Cold
    priority_reasoning: str
    budget_estimate: Optional[str] = None
    urgency: str  # Immediate, Short-term, Medium-term, Long-term
    insights: list[str]
    flags: list[str]  # spam, duplicate, returning, etc.
    recommended_actions: list[str]
    cross_references: list[str]


class RoutingResult(BaseModel):
    agent_id: str
    agent_name: str
    reasoning: str
    confidence: float


class ProcessingResult(BaseModel):
    lead_id: str
    status: str  # pending, processing, completed, error
    intelligence: Optional[IntelligenceResult] = None
    matches: list[MatchResult] = []
    routing: Optional[RoutingResult] = None
    error: Optional[str] = None
    processed_at: Optional[str] = None
