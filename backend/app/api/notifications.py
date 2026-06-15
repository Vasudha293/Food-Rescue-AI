"""
Notification System - in-memory store for demo; swap with Redis/WebSocket in production.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from datetime import datetime
from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/notifications", tags=["Notifications"])

# In-memory notification store (replace with DB table in production)
_notifications: List[dict] = []

class NotificationCreate(BaseModel):
    user_id: int
    message: str
    type: str = "info"  # info, warning, success

@router.post("/", status_code=201)
def send_notification(data: NotificationCreate, current_user: User = Depends(get_current_user)):
    notif = {
        "id": len(_notifications) + 1,
        "user_id": data.user_id,
        "message": data.message,
        "type": data.type,
        "read": False,
        "created_at": datetime.utcnow().isoformat(),
    }
    _notifications.append(notif)
    return notif

@router.get("/me")
def get_my_notifications(current_user: User = Depends(get_current_user)):
    return [n for n in _notifications if n["user_id"] == current_user.id]

@router.patch("/{notif_id}/read")
def mark_read(notif_id: int, current_user: User = Depends(get_current_user)):
    for n in _notifications:
        if n["id"] == notif_id and n["user_id"] == current_user.id:
            n["read"] = True
            return n
    return {"detail": "Not found"}
