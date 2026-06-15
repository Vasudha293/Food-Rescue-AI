"""
Shelf-Life Estimation using XGBoost classifier.
Predicts remaining safe hours for a food item.
"""
import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.preprocessing import LabelEncoder
import joblib
import os

MODEL_PATH = "app/ml/artifacts/shelf_model.json"
CAT_ENCODER_PATH = "app/ml/artifacts/category_encoder.pkl"

# Reference shelf-life table (hours at room temp)
SHELF_LIFE_REFERENCE = {
    "cooked_rice": 6, "cooked_curry": 8, "bread": 24, "pastry": 12,
    "raw_vegetables": 48, "dairy": 12, "cooked_meat": 6, "salad": 4,
    "soup": 8, "dessert": 24, "fruit": 72, "sandwich": 6,
}

def generate_shelf_data(n=800):
    np.random.seed(0)
    categories = list(SHELF_LIFE_REFERENCE.keys())
    data = []
    for _ in range(n):
        cat = np.random.choice(categories)
        base_hours = SHELF_LIFE_REFERENCE[cat]
        temp_c = np.random.uniform(5, 40)
        humidity = np.random.uniform(30, 90)
        hours_since_prep = np.random.uniform(0, base_hours)
        # Remaining shelf life decreases with temp and humidity
        temp_factor = max(0.3, 1 - (temp_c - 20) * 0.02)
        remaining = max(0, (base_hours - hours_since_prep) * temp_factor)
        data.append([cat, temp_c, humidity, hours_since_prep, round(remaining, 1)])
    return pd.DataFrame(data, columns=["category", "temp_c", "humidity", "hours_since_prep", "remaining_hours"])

def train_model():
    os.makedirs("app/ml/artifacts", exist_ok=True)
    df = generate_shelf_data()
    le = LabelEncoder()
    df["cat_enc"] = le.fit_transform(df["category"])

    X = df[["cat_enc", "temp_c", "humidity", "hours_since_prep"]]
    y = df["remaining_hours"]

    model = xgb.XGBRegressor(n_estimators=80, max_depth=3, random_state=42, device="cpu")
    model.fit(X, y)
    model.save_model(MODEL_PATH)
    joblib.dump(le, CAT_ENCODER_PATH)
    return model, le

def load_model():
    if not os.path.exists(MODEL_PATH):
        return train_model()
    model = xgb.XGBRegressor()
    model.load_model(MODEL_PATH)
    le = joblib.load(CAT_ENCODER_PATH)
    return model, le

def estimate_shelf_life(category: str, temp_c: float, humidity: float, hours_since_prep: float) -> dict:
    model, le = load_model()
    cat_enc = le.transform([category])[0] if category in le.classes_ else 0
    features = np.array([[cat_enc, temp_c, humidity, hours_since_prep]])
    remaining = max(0.0, float(model.predict(features)[0]))

    risk = "low" if remaining > 12 else "medium" if remaining > 4 else "high"
    return {"remaining_hours": round(remaining, 1), "risk_level": risk}
