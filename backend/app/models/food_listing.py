from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base

class FoodStatus(str, enum.Enum):
    available = "available"
    matched = "matched"
    picked_up = "picked_up"
    delivered = "delivered"
    expired = "expired"

class FoodListing(Base):
    __tablename__ = "food_listings"

    id = Column(Integer, primary_key=True, index=True)
    donor_id = Column(Integer, ForeignKey("donors.id"))
    food_name = Column(String, nullable=False)
    category = Column(String)       # cooked, raw, bakery, dairy, etc.
    quantity_kg = Column(Float, nullable=False)
    prepared_at = Column(DateTime)
    expires_at = Column(DateTime)
    shelf_life_hours = Column(Float)
    status = Column(Enum(FoodStatus), default=FoodStatus.available)
    description = Column(Text)
    image_url = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    donor = relationship("Donor", back_populates="food_listings")
    donation = relationship("Donation", back_populates="food_listing", uselist=False)
