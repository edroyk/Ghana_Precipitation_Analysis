from sqlalchemy import Boolean, Column, Integer, String, DateTime, ForeignKey, Text, Enum, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from .database import Base


class UserRole(str, enum.Enum):
    OBSERVER = "observer"
    ADMIN = "admin"


class ReportStatus(str, enum.Enum):
    SUBMITTED = "submitted"
    PENDING = "pending"
    MISSED = "missed"


class ReportType(str, enum.Enum):
    METAR = "METAR"
    SPECI = "SPECI"
    TAF = "TAF"
    SYNOP = "SYNOP"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(Enum(UserRole), default=UserRole.OBSERVER)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    station = relationship("Station", back_populates="users")
    reports = relationship("Report", back_populates="observer")


class Station(Base):
    __tablename__ = "stations"

    id = Column(Integer, primary_key=True, index=True)
    icao_code = Column(String(4), unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    location = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    elevation = Column(Float)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    users = relationship("User", back_populates="station")
    reports = relationship("Report", back_populates="station")
    notifications = relationship("Notification", back_populates="station")


class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    observer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Report metadata
    report_type = Column(Enum(ReportType), default=ReportType.METAR)
    report_date = Column(DateTime(timezone=True), nullable=False)
    report_time = Column(String(5), nullable=False)  # e.g., "0000Z"
    status = Column(Enum(ReportStatus), default=ReportStatus.SUBMITTED)
    
    # METAR fields
    wind = Column(String(10))  # e.g., "22010KT"
    visibility = Column(String(20))  # e.g., "8000", "CAVOK"
    weather = Column(String(50))  # e.g., "-RA", "TSRA"
    cloud_1 = Column(String(20))  # e.g., "SCT022"
    cloud_2 = Column(String(20))
    cloud_3 = Column(String(20))
    temperature = Column(Integer)  # in Celsius
    dewpoint = Column(Integer)  # in Celsius
    qnh = Column(Integer)  # in hPa
    remarks = Column(Text)
    
    # Raw METAR string (optional, for validation)
    raw_metar = Column(Text)
    
    # Audit
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    logged_time = Column(DateTime(timezone=True), server_default=func.now())
    
    station = relationship("Station", back_populates="reports")
    observer = relationship("User", back_populates="reports")
    audit_logs = relationship("AuditLog", back_populates="report")


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=True)  # None = all stations
    title = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    is_active = Column(Boolean, default=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)

    station = relationship("Station", back_populates="notifications")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action = Column(String, nullable=False)  # CREATE, UPDATE, DELETE
    changes = Column(Text)  # JSON string of changes
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    report = relationship("Report", back_populates="audit_logs")
