from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.donation import Donation, DonationStatus
from app.models.food_listing import FoodListing, FoodStatus
from app.models.ngo import NGO
from app.models.user import User
from app.ml.matching_engine import match_ngos

router = APIRouter(prefix="/api/donations", tags=["Donations"])

@router.get("/match/{listing_id}")
def get_matches(listing_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Return ranked NGO matches for a food listing."""
    listing = db.query(FoodListing).filter(FoodListing.id == listing_id).first()
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")

    donor = listing.donor
    ngos = db.query(NGO).all()

    # Use donor coords if available, else default to 0,0
    donor_lat = donor.latitude or 0.0
    donor_lon = donor.longitude or 0.0

    ngo_data = [
        {
            "id": n.id,
            "name": n.organization_name,
            "latitude": n.latitude or 0.0,
            "longitude": n.longitude or 0.0,
            "capacity_kg": n.capacity_kg or 100.0,
            "beneficiaries_count": n.beneficiaries_count or 0,
        }
        for n in ngos
    ]
    food_data = {
        "quantity_kg": listing.quantity_kg,
        "shelf_life_remaining_hours": listing.shelf_life_hours or 8,
        "latitude": donor_lat,
        "longitude": donor_lon,
    }
    return match_ngos(food_data, ngo_data)

class DonationCreate(BaseModel):
    listing_id: int
    ngo_id: int
    scheduled_pickup: datetime
    distance_km: Optional[float] = 0.0
    eta_minutes: Optional[float] = 0.0

@router.post("/", status_code=201)
def create_donation(data: DonationCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    listing = db.query(FoodListing).filter(FoodListing.id == data.listing_id).first()
    if not listing or listing.status != FoodStatus.available:
        raise HTTPException(status_code=400, detail="Listing not available")

    donation = Donation(
        food_listing_id=data.listing_id,
        ngo_id=data.ngo_id,
        scheduled_pickup=data.scheduled_pickup,
        distance_km=data.distance_km,
        eta_minutes=data.eta_minutes,
        status=DonationStatus.scheduled,
    )
    listing.status = FoodStatus.matched
    db.add(donation)
    db.commit()
    db.refresh(donation)
    return donation

@router.patch("/{donation_id}/status")
def update_status(donation_id: int, status: DonationStatus, db: Session = Depends(get_db),
                  current_user: User = Depends(get_current_user)):
    donation = db.query(Donation).filter(Donation.id == donation_id).first()
    if not donation:
        raise HTTPException(status_code=404, detail="Donation not found")
    donation.status = status
    if status == DonationStatus.delivered:
        donation.delivered_at = datetime.utcnow()
        donation.food_listing.status = FoodStatus.delivered
    db.commit()
    return donation

@router.get("/")
def list_donations(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Donation).all()
