from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.donation import Donation, DonationStatus
from app.models.food_listing import FoodListing
from app.models.donor import Donor
from app.models.ngo import NGO
from app.models.user import User

router = APIRouter(prefix="/api/reports", tags=["Reports"])

@router.get("/donations-by-status")
def donations_by_status(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    results = db.query(Donation.status, func.count(Donation.id)).group_by(Donation.status).all()
    return [{"status": r[0], "count": r[1]} for r in results]

@router.get("/top-donors")
def top_donors(limit: int = 5, db: Session = Depends(get_db)):
    results = (
        db.query(Donor.organization_name, func.sum(FoodListing.quantity_kg).label("total_kg"))
        .join(FoodListing, FoodListing.donor_id == Donor.id)
        .filter(FoodListing.status == "delivered")
        .group_by(Donor.organization_name)
        .order_by(func.sum(FoodListing.quantity_kg).desc())
        .limit(limit)
        .all()
    )
    return [{"organization": r[0], "total_kg_donated": round(r[1], 2)} for r in results]

@router.get("/top-ngos")
def top_ngos(limit: int = 5, db: Session = Depends(get_db)):
    results = (
        db.query(NGO.organization_name, func.count(Donation.id).label("received"))
        .join(Donation, Donation.ngo_id == NGO.id)
        .filter(Donation.status == DonationStatus.delivered)
        .group_by(NGO.organization_name)
        .order_by(func.count(Donation.id).desc())
        .limit(limit)
        .all()
    )
    return [{"ngo": r[0], "donations_received": r[1]} for r in results]
