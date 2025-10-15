from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, extract, func
from typing import List, Optional
from datetime import datetime, timedelta
from ..database import get_db
from ..models import Report, User, AuditLog, ReportStatus
from ..schemas import (
    ReportCreate,
    ReportUpdate,
    ReportResponse,
    ReportWithDetails,
    DashboardStats
)
from ..auth import get_current_active_user, require_admin
import json

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/", response_model=List[ReportWithDetails])
def get_reports(
    skip: int = 0,
    limit: int = 100,
    station_id: Optional[int] = None,
    year: Optional[int] = None,
    month: Optional[int] = None,
    week: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get reports with optional filtering"""
    query = db.query(Report)
    
    # Filter by station for observers
    if current_user.role == "observer":
        query = query.filter(Report.station_id == current_user.station_id)
    elif station_id:
        query = query.filter(Report.station_id == station_id)
    
    # Filter by year and month
    if year:
        query = query.filter(extract('year', Report.report_date) == year)
    if month:
        query = query.filter(extract('month', Report.report_date) == month)
    
    # Filter by week (1-4)
    if week:
        if week == 1:
            query = query.filter(extract('day', Report.report_date) <= 7)
        elif week == 2:
            query = query.filter(and_(
                extract('day', Report.report_date) > 7,
                extract('day', Report.report_date) <= 14
            ))
        elif week == 3:
            query = query.filter(and_(
                extract('day', Report.report_date) > 14,
                extract('day', Report.report_date) <= 21
            ))
        elif week == 4:
            query = query.filter(extract('day', Report.report_date) > 21)
    
    reports = query.order_by(Report.report_date.desc(), Report.report_time.desc()).offset(skip).limit(limit).all()
    return reports


@router.get("/dashboard/stats", response_model=DashboardStats)
def get_dashboard_stats(
    year: int,
    month: int,
    week: int = Query(..., ge=1, le=4),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get dashboard statistics for a specific week"""
    query = db.query(Report).filter(
        extract('year', Report.report_date) == year,
        extract('month', Report.report_date) == month
    )
    
    # Filter by station for observers
    if current_user.role == "observer":
        query = query.filter(Report.station_id == current_user.station_id)
    
    # Filter by week
    if week == 1:
        query = query.filter(extract('day', Report.report_date) <= 7)
    elif week == 2:
        query = query.filter(and_(
            extract('day', Report.report_date) > 7,
            extract('day', Report.report_date) <= 14
        ))
    elif week == 3:
        query = query.filter(and_(
            extract('day', Report.report_date) > 14,
            extract('day', Report.report_date) <= 21
        ))
    elif week == 4:
        query = query.filter(extract('day', Report.report_date) > 21)
    
    total_reports = query.count()
    submitted = query.filter(Report.status == ReportStatus.SUBMITTED).count()
    pending = query.filter(Report.status == ReportStatus.PENDING).count()
    missed = query.filter(Report.status == ReportStatus.MISSED).count()
    
    completion_rate = (submitted / total_reports * 100) if total_reports > 0 else 0.0
    
    return DashboardStats(
        submitted_count=submitted,
        pending_count=pending,
        missed_count=missed,
        completion_rate=completion_rate,
        week_number=week
    )


@router.get("/{report_id}", response_model=ReportWithDetails)
def get_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific report"""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    
    # Check permissions
    if current_user.role == "observer" and report.station_id != current_user.station_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this report"
        )
    
    return report


@router.post("/", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
def create_report(
    report: ReportCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new report"""
    # Check if report already exists for this station, date, and time
    existing = db.query(Report).filter(
        Report.station_id == report.station_id,
        Report.report_date == report.report_date,
        Report.report_time == report.report_time
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Report already exists for this date and time"
        )
    
    # Check permissions for observers
    if current_user.role == "observer" and report.station_id != current_user.station_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create reports for this station"
        )
    
    # Create report
    db_report = Report(
        **report.dict(),
        observer_id=current_user.id,
        status=ReportStatus.SUBMITTED
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    
    # Create audit log
    audit = AuditLog(
        report_id=db_report.id,
        user_id=current_user.id,
        action="CREATE",
        changes=json.dumps(report.dict(), default=str)
    )
    db.add(audit)
    db.commit()
    
    return db_report


@router.put("/{report_id}", response_model=ReportResponse)
def update_report(
    report_id: int,
    report_update: ReportUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a report"""
    db_report = db.query(Report).filter(Report.id == report_id).first()
    if not db_report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    
    # Check permissions
    if current_user.role == "observer" and db_report.station_id != current_user.station_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this report"
        )
    
    # Track changes for audit
    changes = {}
    update_data = report_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        old_value = getattr(db_report, field)
        if old_value != value:
            changes[field] = {"old": old_value, "new": value}
            setattr(db_report, field, value)
    
    db.commit()
    db.refresh(db_report)
    
    # Create audit log
    if changes:
        audit = AuditLog(
            report_id=db_report.id,
            user_id=current_user.id,
            action="UPDATE",
            changes=json.dumps(changes, default=str)
        )
        db.add(audit)
        db.commit()
    
    return db_report


@router.delete("/{report_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Delete a report (Admin only)"""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    
    # Create audit log
    audit = AuditLog(
        report_id=report.id,
        user_id=current_user.id,
        action="DELETE",
        changes=json.dumps({"deleted": True})
    )
    db.add(audit)
    
    db.delete(report)
    db.commit()
    return None
