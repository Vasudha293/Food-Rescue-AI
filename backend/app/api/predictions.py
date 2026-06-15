from fastapi import APIRouter, Depends, Query
from app.core.auth import get_current_user
from app.models.user import User
from app.ml.surplus_predictor import predict_surplus
from app.ml.shelf_life_estimator import estimate_shelf_life
from app.ml.demand_forecast import forecast_surplus

router = APIRouter(prefix="/api/predict", tags=["Predictions"])

@router.get("/surplus")
def surplus_prediction(
    day_of_week: int = Query(..., ge=0, le=6),
    month: int = Query(..., ge=1, le=12),
    is_weekend: int = Query(0, ge=0, le=1),
    is_holiday: int = Query(0, ge=0, le=1),
    org_type: str = Query("restaurant"),
    avg_covers: int = Query(100),
    event_size: int = Query(0),
    current_user: User = Depends(get_current_user),
):
    kg = predict_surplus(day_of_week, month, is_weekend, is_holiday, org_type, avg_covers, event_size)
    return {"predicted_surplus_kg": kg}

@router.get("/shelf-life")
def shelf_life(
    category: str = Query(...),
    temp_c: float = Query(25.0),
    humidity: float = Query(60.0),
    hours_since_prep: float = Query(0.0),
    current_user: User = Depends(get_current_user),
):
    return estimate_shelf_life(category, temp_c, humidity, hours_since_prep)

@router.get("/forecast/{donor_id}")
def demand_forecast(donor_id: int, periods: int = Query(7, ge=1, le=30),
                    current_user: User = Depends(get_current_user)):
    return forecast_surplus(donor_id, periods)
