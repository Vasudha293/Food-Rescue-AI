from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.volunteer import Volunteer
from app.models.donation import Donation
from app.models.user import User
from app.ml.matching_engine import haversine_km

router = APIRouter(prefix="/api/volunteers", tags=["Volunteers"])

class VolunteerCreate(BaseModel):
    latitude: float
    longitude: float
    vehicle_type: str = "bike"

@router.post("/register", status_code=201)
def register_volunteer(data: VolunteerCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if db.query(Volunteer).filter(Volunteer.user_id == current_user.id).first():
        raise HTTPException(status_code=400, detail="Already registered")
    vol = Volunteer(user_id=current_user.id, **data.dict())
    db.add(vol)
    db.commit()
    db.refresh(vol)
    return vol

@router.get("/nearby")
def nearby_volunteers(lat: float, lon: float, radius_km: float = 10, db: Session = Depends(get_db)):
    """Find available volunteers within radius_km of a pickup point."""
    volunteers = db.query(Volunteer).filter(Volunteer.is_available == True).all()
    nearby = [
        {**v.__dict__, "distance_km": round(haversine_km(lat, lon, v.latitude, v.longitude), 2)}
        for v in volunteers if v.latitude and v.longitude
    ]
    return [v for v in nearby if v["distance_km"] <= radius_km]

@router.patch("/{volunteer_id}/assign/{donation_id}")
def assign_volunteer(volunteer_id: int, donation_id: int, db: Session = Depends(get_db),
                     current_user: User = Depends(get_current_user)):
    donation = db.query(Donation).filter(Donation.id == donation_id).first()
    volunteer = db.query(Volunteer).filter(Volunteer.id == volunteer_id).first()
    if not donation or not volunteer:
        raise HTTPException(status_code=404, detail="Not found")
    donation.volunteer_id = volunteer_id
    volunteer.is_available = False
    db.commit()
    return {"detail": "Volunteer assigned"}
