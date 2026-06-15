# Food Rescue AI 🌿
Surplus Food Prediction and Intelligent Redistribution Platform

## Setup

### Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env   # fill in your DB and API keys
uvicorn app.main:app --reload
```
API docs available at: http://localhost:8000/docs

### Frontend (React)
```bash
cd frontend
npm install
npm start
```
App runs at: http://localhost:3000

### Database
Create a PostgreSQL database named `food_rescue` and update `DATABASE_URL` in `.env`.

## Modules Covered
| # | Module | Endpoint |
|---|--------|----------|
| 1 | Auth | `/api/auth/` |
| 2 | Donor Registration | `/api/donors/` |
| 3 | NGO Registration | `/api/ngos/` |
| 4 | Food Listings | `/api/listings/` |
| 5 | Surplus Prediction (XGBoost) | `/api/predict/surplus` |
| 6 | Shelf-Life Estimation (XGBoost) | `/api/predict/shelf-life` |
| 7 | Donation Matching Engine | `/api/donations/match/{id}` |
| 8 | Distance & ETA | Haversine in matching engine |
| 9 | Pickup Scheduling | `/api/donations/` |
| 10 | Priority Scoring | Computed in matching engine |
| 11 | Volunteer Assignment | `/api/volunteers/` |
| 12 | Delivery Tracking | `/api/donations/{id}/status` |
| 13 | Impact Dashboard | `/api/impact/` |
| 14 | Notifications | `/api/notifications/` |
| 15 | Reports | `/api/reports/` |
| 16 | Admin Panel | `/api/admin/` |

## ML Models
- Surplus Predictor: XGBoost regression on day, org type, covers
- Shelf-Life Estimator: XGBoost regression on category, temperature, humidity
- Demand Forecast: Prophet (7-day rolling forecast per donor)
- Matching Engine: Priority scoring formula (urgency + proximity + capacity + impact)
