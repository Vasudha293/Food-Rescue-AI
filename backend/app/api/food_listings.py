from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.food_listing import FoodListing, FoodStatus
from app.models.donor import Donor
from app.models.user import User
from app.ml.shelf_life_estimator import estimate_shelf_life

router = APIRouter(prefix="/api/listings", tags=["Food Listings"])

class ListingCreate(BaseModel):
    food_name: str
    category: str
    quantity_kg: float
    prepared_at: datetime
    description: Optional[str] = ""
    image_url: Optional[str] = ""
    temp_c: Optional[float] = 25.0
    humidity: Optional[float] = 60.0

@router.post("/", status_code=201)
def create_listing(data: ListingCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    from app.models.user import UserRole
    donor = db.query(Donor).filter(Donor.user_id == current_user.id).first()
    if not donor:
        if current_user.role != UserRole.donor:
            raise HTTPException(status_code=403, detail="Only donors can create listings")
        # Auto-create donor profile for existing donor accounts
        donor = Donor(user_id=current_user.id, organization_name=current_user.name, org_type="other")
        db.add(donor)
        db.flush()

    hours_since_prep = (datetime.utcnow() - data.prepared_at).total_seconds() / 3600
    shelf = estimate_shelf_life(data.category, data.temp_c, data.humidity, hours_since_prep)

    listing = FoodListing(
        donor_id=donor.id,
        food_name=data.food_name,
        category=data.category,
        quantity_kg=data.quantity_kg,
        prepared_at=data.prepared_at,
        shelf_life_hours=shelf["remaining_hours"],
        description=data.description,
        image_url=data.image_url,
    )
    db.add(listing)
    db.commit()
    db.refresh(listing)
    return {**listing.__dict__, "shelf_risk": shelf["risk_level"]}

@router.get("/available")
def get_available_listings(db: Session = Depends(get_db)):
    return db.query(FoodListing).filter(FoodListing.status == FoodStatus.available).all()

@router.get("/{listing_id}")
def get_listing(listing_id: int, db: Session = Depends(get_db)):
    listing = db.query(FoodListing).filter(FoodListing.id == listing_id).first()
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    return listing

@router.delete("/{listing_id}")
def delete_listing(listing_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    listing = db.query(FoodListing).filter(FoodListing.id == listing_id).first()
    if not listing:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(listing)
    db.commit()
    return {"detail": "Deleted"}
