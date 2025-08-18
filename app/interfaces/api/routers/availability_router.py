from fastapi import APIRouter, Depends
from app.interfaces.api.deps import require_permissions

router = APIRouter()

@router.get("/tours/{tour_id}/availability", response_model=list)
async def get_availability(tour_id: int, from_date: str, to_date: str, user=Depends(require_permissions(["inventory.read"]))):
    # Logic to fetch availability for the specified tour and date range
    return []  # Placeholder for actual availability data

@router.get("/tours/{tour_id}/availability/{departure_id}", response_model=dict)
async def get_departure_availability(tour_id: int, departure_id: int, user=Depends(require_permissions(["inventory.read"]))):
    # Logic to fetch availability for a specific departure
    return {}  # Placeholder for actual departure availability data