from sqlalchemy import Column, Integer, Float, DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base

class DonationStatus(str, enum.Enum):
    pending = "pending"
    scheduled = "scheduled"
    in_transit = "in_transit"
    delivered = "delivered"
    cancelled = "cancelled"

class Donation(Base):
    __tablename__ = "donations"

    id = Column(Integer, primary_key=True, index=True)
    food_listing_id = Column(Integer, ForeignKey("food_listings.id"), unique=True)
    ngo_id = Column(Integer, ForeignKey("ngos.id"))
    volunteer_id = Column(Integer, ForeignKey("volunteers.id"), nullable=True)
    status = Column(Enum(DonationStatus), default=DonationStatus.pending)
    priority_score = Column(Float, default=0.0)
    distance_km = Column(Float)
    eta_minutes = Column(Float)
    scheduled_pickup = Column(DateTime)
    delivered_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    food_listing = relationship("FoodListing", back_populates="donation")
    ngo = relationship("NGO", back_populates="donations")
    volunteer = relationship("Volunteer", back_populates="donations")
