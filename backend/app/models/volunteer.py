from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Volunteer(Base):
    __tablename__ = "volunteers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    latitude = Column(Float)
    longitude = Column(Float)
    is_available = Column(Boolean, default=True)
    vehicle_type = Column(String)   # bike, car, van
    total_deliveries = Column(Integer, default=0)
    rating = Column(Float, default=5.0)

    donations = relationship("Donation", back_populates="volunteer")
