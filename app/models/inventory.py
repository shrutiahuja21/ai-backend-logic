from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class SKU(Base):
    __tablename__ = "skus"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    category = Column(String)
    unit_price = Column(Float)

    stock_levels = relationship("StockLevel", back_populates="sku")
    reorder_alerts = relationship("ReorderAlert", back_populates="sku")

class StockLevel(Base):
    __tablename__ = "stock_levels"

    id = Column(Integer, primary_key=True, index=True)
    sku_id = Column(Integer, ForeignKey("skus.id"))
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    quantity = Column(Integer)
    last_updated = Column(DateTime, default=datetime.utcnow)

    sku = relationship("SKU", back_populates="stock_levels")

class ReorderAlert(Base):
    __tablename__ = "reorder_alerts"

    id = Column(Integer, primary_key=True, index=True)
    sku_id = Column(Integer, ForeignKey("skus.id"))
    threshold = Column(Integer)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    sku = relationship("SKU", back_populates="reorder_alerts")
