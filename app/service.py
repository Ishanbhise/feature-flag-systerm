"""
Service layer: business logic. Routes call this; this calls the repository.
"""
from typing import List, Optional

from app.models import FlagCreate, FlagResponse
from app import repository


def get_flag(db_path: str, name: str) -> Optional[FlagResponse]:
    """Get one flag by name. Returns None if not found."""
    row = repository.get_flag(db_path, name)
    if row is None:
        return None
    return FlagResponse(**row)


def get_all_flags(db_path: str) -> List[FlagResponse]:
    """Get all flags."""
    rows = repository.get_all_flags(db_path)
    return [FlagResponse(**r) for r in rows]


def set_flag(db_path: str, data: FlagCreate) -> FlagResponse:
    """Create or update a flag."""
    row = repository.set_flag(
        db_path,
        name=data.name,
        enabled=data.enabled,
        description=data.description,
    )
    return FlagResponse(**row)
