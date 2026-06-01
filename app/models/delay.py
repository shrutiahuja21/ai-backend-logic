from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class DelayPrediction(Base):
    __tablename__ = "delay_predictions"

    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(Integer, index=True)
    predicted_delay_minutes = Column(Float)
    probability = Column(Float)
    reason = Column(String)
    model_version = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class DelayRootCause(Base):
    __tablename__ = "delay_root_causes"

    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(Integer, index=True)
    cause_category = Column(String)  # weather, traffic, technical, customs
    description = Column(String)
    impact_duration_minutes = Column(Integer)
    detected_at = Column(DateTime, default=datetime.utcnow)
