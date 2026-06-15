from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine

# Import ALL models before create_all so SQLAlchemy relationships resolve correctly
from app.models.user import User
from app.models.donor import Donor
from app.models.ngo import NGO
from app.models.food_listing import FoodListing
from app.models.donation import Donation
from app.models.volunteer import Volunteer

from app.api import auth, donors, ngos, food_listings, donations, predictions, volunteers, impact, reports, admin, notifications

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Food Rescue AI",
    description="Surplus Food Prediction and Intelligent Redistribution Platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers
for router in [
    auth.router, donors.router, ngos.router, food_listings.router,
    donations.router, predictions.router, volunteers.router,
    impact.router, reports.router, admin.router, notifications.router,
]:
    app.include_router(router)

@app.get("/")
def root():
    return {"message": "Food Rescue AI API is running"}
