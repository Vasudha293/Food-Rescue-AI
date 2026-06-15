from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.donor import Donor
from app.models.user import User

router = APIRouter(prefix="/api/donors", tags=["Donors"])

class DonorCreate(BaseModel):
    organization_name: str
    org_type: str
    address: str
    latitude: float
    longitude: float
    avg_daily_surplus_kg: Optional[float] = 0.0

@router.post("/register", status_code=201)
def register_donor(data: DonorCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if db.query(Donor).filter(Donor.user_id == current_user.id).first():
        raise HTTPException(status_code=400, detail="Donor profile already exists")
    donor = Donor(user_id=current_user.id, **data.dict())
    db.add(donor)
    db.commit()
    db.refresh(donor)
    return donor

@router.get("/me")
def get_my_profile(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    donor = db.query(Donor).filter(Donor.user_id == current_user.id).first()
    if not donor:
        raise HTTPException(status_code=404, detail="Donor profile not found")
    return donor

@router.get("/{donor_id}")
def get_donor(donor_id: int, db: Session = Depends(get_db)):
    donor = db.query(Donor).filter(Donor.id == donor_id).first()
    if not donor:
        raise HTTPException(status_code=404, detail="Donor not found")
    return donor
