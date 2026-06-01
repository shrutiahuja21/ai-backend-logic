from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    location = Column(String)
    total_capacity = Column(Float)

    zones = relationship("Zone", back_populates="warehouse")

class Zone(Base):
    __tablename__ = "zones"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    name = Column(String)
    zone_type = Column(String)  # ambient, chilled, frozen
    current_utilisation = Column(Float)

    warehouse = relationship("Warehouse", back_populates="zones")
    pick_records = relationship("PickRecord", back_populates="zone")

class PickRecord(Base):
    __tablename__ = "pick_records"

    id = Column(Integer, primary_key=True, index=True)
    zone_id = Column(Integer, ForeignKey("zones.id"))
    sku_id = Column(Integer, ForeignKey("skus.id"))
    quantity = Column(Integer)
    picked_at = Column(DateTime, default=datetime.utcnow)
    picker_id = Column(Integer, ForeignKey("users.id"))

    zone = relationship("Zone", back_populates="pick_records")
