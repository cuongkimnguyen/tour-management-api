from fastapi import APIRouter, HTTPException
from app.domain.tours.entities import Tour  # Assuming Tour entity is defined in entities.py
from app.application.tours.use_cases import CreateTour, ListTours  # Assuming use cases are defined

router = APIRouter()

@router.post("/tours", response_model=Tour)
async def create_tour(tour: Tour):
    created_tour = await CreateTour(tour)
    if not created_tour:
        raise HTTPException(status_code=400, detail="Tour creation failed")
    return created_tour

@router.get("/tours", response_model=list[Tour])
async def list_tours():
    tours = await ListTours()
    return tours