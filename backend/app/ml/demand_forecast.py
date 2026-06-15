"""
Demand Forecasting using Prophet.
Forecasts daily surplus food availability for a donor over the next N days.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except ImportError:
    PROPHET_AVAILABLE = False

def generate_historical_data(donor_id: int, days: int = 90) -> pd.DataFrame:
    """Simulate historical daily surplus data for a donor."""
    np.random.seed(donor_id)
    dates = [datetime.today() - timedelta(days=i) for i in range(days, 0, -1)]
    surplus = np.random.uniform(5, 60, days) + np.sin(np.arange(days) * 2 * np.pi / 7) * 10
    return pd.DataFrame({"ds": dates, "y": np.clip(surplus, 0, None)})

def forecast_surplus(donor_id: int, periods: int = 7) -> list:
    """
    Returns a list of {date, predicted_surplus_kg} for the next `periods` days.
    Falls back to simple moving average if Prophet is unavailable.
    """
    df = generate_historical_data(donor_id)

    if PROPHET_AVAILABLE:
        model = Prophet(daily_seasonality=False, weekly_seasonality=True, yearly_seasonality=False)
        model.fit(df)
        future = model.make_future_dataframe(periods=periods)
        forecast = model.predict(future).tail(periods)
        return [
            {"date": str(row["ds"].date()), "predicted_surplus_kg": round(max(0, row["yhat"]), 2)}
            for _, row in forecast.iterrows()
        ]
    else:
        # Simple 7-day moving average fallback
        avg = df["y"].tail(7).mean()
        return [
            {"date": str((datetime.today() + timedelta(days=i)).date()), "predicted_surplus_kg": round(avg, 2)}
            for i in range(1, periods + 1)
        ]
