from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.interfaces.api.routers import auth_router, org_router, tour_router, availability_router, booking_router

app = FastAPI(title="Tour Management API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router, prefix="/auth", tags=["auth"])
app.include_router(org_router.router, prefix="/orgs", tags=["organizations"])
app.include_router(tour_router.router, prefix="/tours", tags=["tours"])
app.include_router(availability_router.router, prefix="/availability", tags=["availability"])
app.include_router(booking_router.router, prefix="/bookings", tags=["bookings"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Tour Management API"}

# The Swagger UI can be accessed at /docs after running the application.