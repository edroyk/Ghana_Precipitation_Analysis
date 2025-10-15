from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, List
from datetime import datetime
from .models import UserRole, ReportStatus, ReportType
import re


# ============= User Schemas =============
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str
    station_id: Optional[int] = None
    role: UserRole = UserRole.OBSERVER


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    station_id: Optional[int] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: int
    role: UserRole
    station_id: Optional[int]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ============= Station Schemas =============
class StationBase(BaseModel):
    icao_code: str = Field(..., min_length=4, max_length=4)
    name: str
    location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    elevation: Optional[float] = None

    @validator('icao_code')
    def validate_icao(cls, v):
        if not v.isupper():
            raise ValueError('ICAO code must be uppercase')
        return v


class StationCreate(StationBase):
    pass


class StationResponse(StationBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ============= Report Schemas =============
class ReportBase(BaseModel):
    report_type: ReportType = ReportType.METAR
    report_date: datetime
    report_time: str = Field(..., pattern=r'^\d{4}Z$')
    wind: Optional[str] = Field(None, max_length=10)
    visibility: Optional[str] = Field(None, max_length=20)
    weather: Optional[str] = Field(None, max_length=50)
    cloud_1: Optional[str] = Field(None, max_length=20)
    cloud_2: Optional[str] = Field(None, max_length=20)
    cloud_3: Optional[str] = Field(None, max_length=20)
    temperature: Optional[int] = None
    dewpoint: Optional[int] = None
    qnh: Optional[int] = Field(None, ge=900, le=1100)
    remarks: Optional[str] = None

    @validator('wind')
    def validate_wind(cls, v):
        if v and not re.match(r'^(VRB|\d{3})\d{2,3}(G\d{2,3})?KT$', v):
            raise ValueError('Invalid wind format. Use format like 22010KT or 27015G25KT')
        return v

    @validator('visibility')
    def validate_visibility(cls, v):
        if v and v != 'CAVOK' and not re.match(r'^\d{4}$', v):
            raise ValueError('Invalid visibility format. Use 4-digit meters or CAVOK')
        return v

    @validator('cloud_1', 'cloud_2', 'cloud_3')
    def validate_cloud(cls, v):
        if v and not re.match(r'^(FEW|SCT|BKN|OVC)\d{3}$', v):
            raise ValueError('Invalid cloud format. Use format like SCT022')
        return v


class ReportCreate(ReportBase):
    station_id: int


class ReportUpdate(BaseModel):
    wind: Optional[str] = None
    visibility: Optional[str] = None
    weather: Optional[str] = None
    cloud_1: Optional[str] = None
    cloud_2: Optional[str] = None
    cloud_3: Optional[str] = None
    temperature: Optional[int] = None
    dewpoint: Optional[int] = None
    qnh: Optional[int] = None
    remarks: Optional[str] = None
    status: Optional[ReportStatus] = None


class ReportResponse(ReportBase):
    id: int
    station_id: int
    observer_id: int
    status: ReportStatus
    created_at: datetime
    updated_at: Optional[datetime]
    logged_time: datetime

    class Config:
        from_attributes = True


class ReportWithDetails(ReportResponse):
    station: StationResponse
    observer: UserResponse


# ============= Notification Schemas =============
class NotificationBase(BaseModel):
    title: str
    message: str
    station_id: Optional[int] = None  # None means all stations
    expires_at: Optional[datetime] = None


class NotificationCreate(NotificationBase):
    pass


class NotificationResponse(NotificationBase):
    id: int
    is_active: bool
    created_by: int
    created_at: datetime

    class Config:
        from_attributes = True


# ============= Auth Schemas =============
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


class LoginRequest(BaseModel):
    username: str
    password: str


# ============= Analytics Schemas =============
class DashboardStats(BaseModel):
    submitted_count: int
    pending_count: int
    missed_count: int
    completion_rate: float
    week_number: int


class WeeklyStats(BaseModel):
    week_1: DashboardStats
    week_2: DashboardStats
    week_3: DashboardStats
    week_4: DashboardStats


# ============= Export Schemas =============
class ExportRequest(BaseModel):
    station_id: int
    year: int
    month: int
