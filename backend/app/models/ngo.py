from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class NGO(Base):
    __tablename__ = "ngos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    organization_name = Column(String, nullable=False)
    address = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    capacity_kg = Column(Float, default=100.0)
    beneficiaries_count = Column(Integer, default=0)
    food_preferences = Column(String)  # comma-separated: veg, non-veg, etc.

    user = relationship("User", back_populates="ngo_profile")
    donations = relationship("Donation", back_populates="ngo")
