# FILE: /tourchatpro-be/tourchatpro-be/app/interfaces/api/routers/__init__.py
from fastapi import APIRouter

router = APIRouter()

from .auth_router import router as auth_router
from .org_router import router as org_router
from .tour_router import router as tour_router
from .availability_router import router as availability_router
from .booking_router import router as booking_router

router.include_router(auth_router, prefix="/auth", tags=["auth"])
router.include_router(org_router, prefix="/orgs", tags=["organizations"])
router.include_router(tour_router, prefix="/tours", tags=["tours"])
router.include_router(availability_router, prefix="/availability", tags=["availability"])
router.include_router(booking_router, prefix="/bookings", tags=["bookings"])