"""
Core data models using SQLAlchemy ORM.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from ..database.database import Base

class SurgicalInstrument(Base):
    __tablename__ = "surgical_instruments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    manufacturer = Column(String, nullable=False)
    serial_number = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    data_points = relationship("SurgicalDataPoint", back_populates="instrument")

class SurgerySession(Base):
    __tablename__ = "surgery_sessions"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, nullable=False)
    surgeon_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)

    data_points = relationship("SurgicalDataPoint", back_populates="session")

class SurgicalDataPoint(Base):
    __tablename__ = "surgical_data_points"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    instrument_id = Column(Integer, ForeignKey("surgical_instruments.id"), nullable=False)
    session_id = Column(Integer, ForeignKey("surgery_sessions.id"), nullable=False)
    data_value = Column(Float, nullable=False)

    instrument = relationship("SurgicalInstrument", back_populates="data_points")
    session = relationship("SurgerySession", back_populates="data_points")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, nullable=False)  # e.g., surgeon, nurse, admin
    created_at = Column(DateTime, default=datetime.utcnow)

    sessions = relationship("SurgerySession", backref="surgeon")
