from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List
from datetime import datetime
from ..database import get_db
from ..models import Notification, User
from ..schemas import NotificationCreate, NotificationResponse
from ..auth import get_current_active_user, require_admin

router = APIRouter(prefix="/api/notifications", tags=["Notifications"])


@router.get("/", response_model=List[NotificationResponse])
def get_notifications(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get active notifications for current user's station"""
    query = db.query(Notification).filter(
        Notification.is_active == True,
        or_(
            Notification.expires_at == None,
            Notification.expires_at > datetime.utcnow()
        )
    )
    
    # Filter by station for observers
    if current_user.role == "observer":
        query = query.filter(
            or_(
                Notification.station_id == None,  # Global notifications
                Notification.station_id == current_user.station_id
            )
        )
    
    notifications = query.order_by(Notification.created_at.desc()).all()
    return notifications


@router.post("/", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
def create_notification(
    notification: NotificationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Create a new notification (Admin only)"""
    db_notification = Notification(
        **notification.dict(),
        created_by=current_user.id
    )
    db.add(db_notification)
    db.commit()
    db.refresh(db_notification)
    return db_notification


@router.delete("/{notification_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_notification(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Deactivate a notification (Admin only)"""
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found"
        )
    
    notification.is_active = False
    db.commit()
    return None
