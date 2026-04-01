"""Pydantic models for sync history tracking."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class FieldChange(BaseModel):
    old_value: Any = None
    new_value: Any = None


class SyncHistoryEntry(BaseModel):
    id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    operation: str  # CREATE, UPDATE
    object_type: str  # Lead, Task, Opportunity
    record_id: str
    lead_id: str
    fields_changed: dict[str, FieldChange] = {}
