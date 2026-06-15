"""
Donation Matching Engine + Priority Scoring.
Scores and ranks NGOs for a given food listing based on:
- Distance
- Capacity
- Shelf-life urgency
- Beneficiary count
"""
import math
from typing import List, Dict

def haversine_km(lat1, lon1, lat2, lon2) -> float:
    """Calculate distance in km between two coordinates."""
    R = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def compute_priority_score(distance_km: float, shelf_life_remaining_hours: float,
                            ngo_capacity_kg: float, quantity_kg: float,
                            beneficiaries: int) -> float:
    """
    Higher score = higher priority match.
    Factors: urgency (low shelf life), proximity, capacity fit, beneficiary impact.
    """
    urgency = max(0, 1 - shelf_life_remaining_hours / 24)   # 0-1, higher if expiring soon
    proximity = max(0, 1 - distance_km / 50)                # 0-1, higher if closer
    capacity_fit = min(1.0, ngo_capacity_kg / max(quantity_kg, 1))
    impact = min(1.0, beneficiaries / 500)

    score = (urgency * 0.35) + (proximity * 0.30) + (capacity_fit * 0.20) + (impact * 0.15)
    return round(score * 100, 2)

def match_ngos(food: Dict, ngos: List[Dict]) -> List[Dict]:
    """
    food: {quantity_kg, shelf_life_remaining_hours, latitude, longitude}
    ngos: list of {id, name, latitude, longitude, capacity_kg, beneficiaries_count}
    Returns sorted list with scores and distances.
    """
    results = []
    for ngo in ngos:
        dist = haversine_km(food["latitude"], food["longitude"], ngo["latitude"], ngo["longitude"])
        score = compute_priority_score(
            distance_km=dist,
            shelf_life_remaining_hours=food["shelf_life_remaining_hours"],
            ngo_capacity_kg=ngo["capacity_kg"],
            quantity_kg=food["quantity_kg"],
            beneficiaries=ngo["beneficiaries_count"],
        )
        results.append({**ngo, "distance_km": round(dist, 2), "priority_score": score})

    return sorted(results, key=lambda x: x["priority_score"], reverse=True)
