from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Donor(Base):
    __tablename__ = "donors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    organization_name = Column(String, nullable=False)
    org_type = Column(String)  # restaurant, hotel, bakery, caterer, event
    address = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    avg_daily_surplus_kg = Column(Float, default=0.0)

    user = relationship("User", back_populates="donor_profile")
    food_listings = relationship("FoodListing", back_populates="donor")
