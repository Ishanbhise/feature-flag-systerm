"""
Pydantic models for request/response validation and API docs.
"""
from typing import Optional

from pydantic import BaseModel, Field


class FlagCreate(BaseModel):
    """Body for creating or updating a flag."""

    name: str = Field(..., min_length=1, description="Unique flag name")
    enabled: bool = Field(..., description="Whether the feature is on or off")
    description: Optional[str] = Field(None, description="Optional description")


class FlagResponse(BaseModel):
    """Response shape for a single flag."""

    name: str
    enabled: bool
    description: Optional[str] = None

    model_config = {"from_attributes": True}
