from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.donation import Donation, DonationStatus
from app.models.food_listing import FoodListing
from app.models.user import User

router = APIRouter(prefix="/api/impact", tags=["Impact Dashboard"])

@router.get("/summary")
def impact_summary(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    total_donations = db.query(Donation).count()
    delivered = db.query(Donation).filter(Donation.status == DonationStatus.delivered).count()

    total_kg = db.query(func.sum(FoodListing.quantity_kg)).filter(
        FoodListing.status == "delivered"
    ).scalar() or 0.0

    # Rough estimates
    meals_saved = int(total_kg / 0.4)          # ~400g per meal
    co2_saved_kg = round(total_kg * 2.5, 2)    # ~2.5 kg CO2 per kg food waste avoided

    return {
        "total_donations": total_donations,
        "delivered_donations": delivered,
        "total_food_rescued_kg": round(total_kg, 2),
        "estimated_meals_saved": meals_saved,
        "estimated_co2_saved_kg": co2_saved_kg,
    }

@router.get("/by-donor/{donor_id}")
def donor_impact(donor_id: int, db: Session = Depends(get_db)):
    listings = db.query(FoodListing).filter(
        FoodListing.donor_id == donor_id,
        FoodListing.status == "delivered"
    ).all()
    total_kg = sum(l.quantity_kg for l in listings)
    return {
        "donor_id": donor_id,
        "total_donations": len(listings),
        "total_food_kg": round(total_kg, 2),
        "meals_saved": int(total_kg / 0.4),
    }
