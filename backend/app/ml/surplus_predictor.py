"""
Surplus Quantity Prediction using XGBoost.
Predicts how much food (kg) a donor will have surplus on a given day.
"""
import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
import os

MODEL_PATH = "app/ml/artifacts/surplus_model.json"
ENCODER_PATH = "app/ml/artifacts/org_type_encoder.pkl"

def generate_sample_data(n=1000) -> pd.DataFrame:
    """Generate synthetic training data."""
    np.random.seed(42)
    org_types = ["restaurant", "hotel", "bakery", "caterer", "event"]
    data = pd.DataFrame({
        "day_of_week": np.random.randint(0, 7, n),
        "month": np.random.randint(1, 13, n),
        "is_weekend": np.random.randint(0, 2, n),
        "is_holiday": np.random.randint(0, 2, n),
        "org_type": np.random.choice(org_types, n),
        "avg_covers": np.random.randint(20, 500, n),
        "event_size": np.random.randint(0, 1000, n),
        "surplus_kg": np.random.uniform(2, 80, n),
    })
    return data

def train_model():
    os.makedirs("app/ml/artifacts", exist_ok=True)
    df = generate_sample_data()

    le = LabelEncoder()
    df["org_type_enc"] = le.fit_transform(df["org_type"])

    features = ["day_of_week", "month", "is_weekend", "is_holiday", "org_type_enc", "avg_covers", "event_size"]
    X = df[features]
    y = df["surplus_kg"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = xgb.XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.1, random_state=42, device="cpu")
    model.fit(X_train, y_train)

    mae = mean_absolute_error(y_test, model.predict(X_test))
    print(f"Surplus Predictor MAE: {mae:.2f} kg")

    model.save_model(MODEL_PATH)
    joblib.dump(le, ENCODER_PATH)
    return model, le

def load_model():
    if not os.path.exists(MODEL_PATH):
        return train_model()
    model = xgb.XGBRegressor()
    model.load_model(MODEL_PATH)
    le = joblib.load(ENCODER_PATH)
    return model, le

def predict_surplus(day_of_week: int, month: int, is_weekend: int, is_holiday: int,
                    org_type: str, avg_covers: int, event_size: int = 0) -> float:
    model, le = load_model()
    org_type_enc = le.transform([org_type])[0] if org_type in le.classes_ else 0
    features = np.array([[day_of_week, month, is_weekend, is_holiday, org_type_enc, avg_covers, event_size]])
    return round(float(model.predict(features)[0]), 2)
