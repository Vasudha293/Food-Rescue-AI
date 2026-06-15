from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.ngo import NGO
from app.models.user import User

router = APIRouter(prefix="/api/ngos", tags=["NGOs"])

class NGOCreate(BaseModel):
    organization_name: str
    address: str
    latitude: float
    longitude: float
    capacity_kg: Optional[float] = 100.0
    beneficiaries_count: Optional[int] = 0
    food_preferences: Optional[str] = ""

@router.post("/register", status_code=201)
def register_ngo(data: NGOCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if db.query(NGO).filter(NGO.user_id == current_user.id).first():
        raise HTTPException(status_code=400, detail="NGO profile already exists")
    ngo = NGO(user_id=current_user.id, **data.dict())
    db.add(ngo)
    db.commit()
    db.refresh(ngo)
    return ngo

@router.get("/")
def list_ngos(db: Session = Depends(get_db)):
    return db.query(NGO).all()

@router.get("/me")
def get_my_profile(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ngo = db.query(NGO).filter(NGO.user_id == current_user.id).first()
    if not ngo:
        raise HTTPException(status_code=404, detail="NGO profile not found")
    return ngo
