from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    contact_info = Column(String)
    rating = Column(Float)

    risk_scores = relationship("RiskScore", back_populates="supplier")
    risk_events = relationship("RiskEvent", back_populates="supplier")

class RiskScore(Base):
    __tablename__ = "risk_scores"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"))
    score = Column(Float)
    on_time_delivery_rate = Column(Float)
    lead_time_variance = Column(Float)
    calculated_at = Column(DateTime, default=datetime.utcnow)

    supplier = relationship("Supplier", back_populates="risk_scores")

class RiskEvent(Base):
    __tablename__ = "risk_events"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"))
    event_type = Column(String)
    description = Column(String)
    severity = Column(String)
    occurred_at = Column(DateTime, default=datetime.utcnow)

    supplier = relationship("Supplier", back_populates="risk_events")
