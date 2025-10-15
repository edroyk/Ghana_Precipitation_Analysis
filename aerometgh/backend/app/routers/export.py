from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import extract, and_
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from datetime import datetime
from pathlib import Path
import tempfile
from ..database import get_db
from ..models import Report, Station, User
from ..schemas import ExportRequest
from ..auth import require_admin

router = APIRouter(prefix="/api/export", tags=["Export"])


def create_excel_export(station: Station, reports: list, year: int, month: int) -> str:
    """Create Excel file with weekly sheets"""
    wb = Workbook()
    
    # Remove default sheet
    wb.remove(wb.active)
    
    # Month name
    month_name = datetime(year, month, 1).strftime("%B")
    
    # Create sheets for each week
    for week in range(1, 5):
        sheet_name = f"Week {week}"
        ws = wb.create_sheet(sheet_name)
        
        # Headers
        headers = [
            "Date", "Time (Z)", "Report Type", "Wind", "Visibility",
            "Weather", "Cloud 1", "Cloud 2", "Cloud 3",
            "Temp/Dew", "QNH", "Remarks", "Observer", "Logged Time"
        ]
        
        # Style headers
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        
        for col, header in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Filter reports for this week
        week_reports = [r for r in reports if get_week_number(r.report_date) == week]
        
        # Add data rows
        for row, report in enumerate(week_reports, start=2):
            ws.cell(row=row, column=1).value = report.report_date.strftime("%Y-%m-%d")
            ws.cell(row=row, column=2).value = report.report_time
            ws.cell(row=row, column=3).value = report.report_type.value
            ws.cell(row=row, column=4).value = report.wind
            ws.cell(row=row, column=5).value = report.visibility
            ws.cell(row=row, column=6).value = report.weather
            ws.cell(row=row, column=7).value = report.cloud_1
            ws.cell(row=row, column=8).value = report.cloud_2
            ws.cell(row=row, column=9).value = report.cloud_3
            
            temp_dew = f"{report.temperature}/{report.dewpoint}" if report.temperature and report.dewpoint else ""
            ws.cell(row=row, column=10).value = temp_dew
            
            ws.cell(row=row, column=11).value = report.qnh
            ws.cell(row=row, column=12).value = report.remarks
            ws.cell(row=row, column=13).value = report.observer.username if report.observer else ""
            ws.cell(row=row, column=14).value = report.logged_time.strftime("%Y-%m-%d %H:%M") if report.logged_time else ""
        
        # Auto-adjust column widths
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width
    
    # Save to temporary file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
    filename = f"{station.icao_code}_METAR_{month_name}_{year}.xlsx"
    wb.save(temp_file.name)
    
    return temp_file.name, filename


def get_week_number(date: datetime) -> int:
    """Get week number (1-4) from date"""
    day = date.day
    if day <= 7:
        return 1
    elif day <= 14:
        return 2
    elif day <= 21:
        return 3
    else:
        return 4


@router.post("/")
def export_reports(
    export_request: ExportRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Export monthly reports to Excel (Admin only)"""
    # Get station
    station = db.query(Station).filter(Station.id == export_request.station_id).first()
    if not station:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Station not found"
        )
    
    # Get reports for the month
    reports = db.query(Report).filter(
        Report.station_id == export_request.station_id,
        extract('year', Report.report_date) == export_request.year,
        extract('month', Report.report_date) == export_request.month
    ).order_by(Report.report_date, Report.report_time).all()
    
    if not reports:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No reports found for this period"
        )
    
    # Create Excel file
    temp_path, filename = create_excel_export(
        station, reports, export_request.year, export_request.month
    )
    
    return FileResponse(
        path=temp_path,
        filename=filename,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
