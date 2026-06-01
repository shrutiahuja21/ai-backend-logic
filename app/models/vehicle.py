from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    plate_number = Column(String, unique=True, index=True)
    vehicle_type = Column(String)
    capacity_weight = Column(Float)
    capacity_volume = Column(Float)
    current_status = Column(String)  # idle, in_transit, maintenance
    last_gps_latitude = Column(Float)
    last_gps_longitude = Column(Float)
    last_sync_at = Column(DateTime)

    drivers = relationship("Driver", back_populates="vehicle")
    fuel_logs = relationship("FuelLog", back_populates="vehicle")

class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    license_number = Column(String, unique=True)
    phone_number = Column(String)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    is_active = Column(Boolean, default=True)

    vehicle = relationship("Vehicle", back_populates="drivers")

class FuelLog(Base):
    __tablename__ = "fuel_logs"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    fuel_amount = Column(Float)
    cost = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

    vehicle = relationship("Vehicle", back_populates="fuel_logs")
