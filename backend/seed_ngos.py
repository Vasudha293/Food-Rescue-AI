"""Seed sample NGO users and profiles into the database."""
import sys
sys.path.insert(0, ".")

from app.core.database import SessionLocal
from app.core.auth import hash_password
# Import all models to resolve SQLAlchemy relationships
from app.models.user import User, UserRole
from app.models.donor import Donor
from app.models.ngo import NGO
from app.models.food_listing import FoodListing
from app.models.donation import Donation
from app.models.volunteer import Volunteer

db = SessionLocal()

ngos = [
    {"name": "City Food Bank", "email": "cityfoodbank@example.com", "org": "City Food Bank", "address": "123 Main St", "lat": 12.9716, "lon": 77.5946, "capacity": 500, "beneficiaries": 300},
    {"name": "Hope Shelter", "email": "hopeshelter@example.com", "org": "Hope Shelter", "address": "456 Park Ave", "lat": 12.9352, "lon": 77.6245, "capacity": 200, "beneficiaries": 150},
    {"name": "Green Meals NGO", "email": "greenmeals@example.com", "org": "Green Meals NGO", "address": "789 Lake Rd", "lat": 12.9900, "lon": 77.5500, "capacity": 350, "beneficiaries": 250},
    {"name": "Community Kitchen", "email": "commkitchen@example.com", "org": "Community Kitchen", "address": "321 River Blvd", "lat": 13.0100, "lon": 77.5700, "capacity": 150, "beneficiaries": 100},
]

for n in ngos:
    existing = db.query(User).filter(User.email == n["email"]).first()
    if existing:
        print(f"Skipping {n['email']} — already exists")
        continue
    user = User(name=n["name"], email=n["email"], hashed_password=hash_password("password123"),
                role=UserRole.ngo, phone="")
    db.add(user)
    db.flush()
    ngo = NGO(user_id=user.id, organization_name=n["org"], address=n["address"],
              latitude=n["lat"], longitude=n["lon"], capacity_kg=n["capacity"],
              beneficiaries_count=n["beneficiaries"])
    db.add(ngo)
    print(f"Added NGO: {n['org']}")

db.commit()
db.close()
print("Done.")
