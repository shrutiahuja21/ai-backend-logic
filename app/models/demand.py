from sqlalchemy import Column, Integer, String, Float, DateTime, Date
from app.db.base import Base
from datetime import datetime

class DemandForecast(Base):
    __tablename__ = "demand_forecasts"

    id = Column(Integer, primary_key=True, index=True)
    sku_id = Column(Integer, index=True)
    forecast_date = Column(Date)
    predicted_quantity = Column(Float)
    confidence_interval_lower = Column(Float)
    confidence_interval_upper = Column(Float)
    model_version = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class ActualDemand(Base):
    __tablename__ = "actual_demand"

    id = Column(Integer, primary_key=True, index=True)
    sku_id = Column(Integer, index=True)
    date = Column(Date)
    actual_quantity = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
