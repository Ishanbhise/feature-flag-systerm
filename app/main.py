"""
FastAPI app: routes only. Each endpoint parses the request, calls the service, returns the response.
"""
from typing import List

from fastapi import FastAPI, HTTPException

from app.config import DATABASE_PATH
from app.models import FlagCreate, FlagResponse
from app import repository
from app import service

app = FastAPI(
    title="Feature Flag API",
    description="Turn features on/off without deploying new code.",
    version="1.0.0",
)


@app.on_event("startup")
def startup():
    """Ensure the database and table exist when the app starts."""
    repository.init_db(DATABASE_PATH)


@app.get("/flags", response_model=List[FlagResponse])
def list_flags():
    """List all feature flags."""
    return service.get_all_flags(DATABASE_PATH)


@app.get("/flags/{name}", response_model=FlagResponse)
def get_flag(name: str):
    """Get a single flag by name. Returns 404 if not found."""
    flag = service.get_flag(DATABASE_PATH, name)
    if flag is None:
        raise HTTPException(status_code=404, detail="Flag not found")
    return flag


@app.patch("/flags", response_model=FlagResponse)
def create_or_update_flag(data: FlagCreate):
    """Create or update a flag. Use PATCH so the same endpoint can upsert."""
    return service.set_flag(DATABASE_PATH, data)
