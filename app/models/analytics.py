from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from app.db.base import Base
from datetime import datetime

class CostRecord(Base):
    __tablename__ = "cost_records"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, index=True)  # transport, warehouse, fuel, labor
    amount = Column(Float)
    currency = Column(String, default="USD")
    recorded_at = Column(DateTime, default=datetime.utcnow)
    metadata_json = Column(JSON)

class KPISnapshot(Base):
    __tablename__ = "kpi_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    value = Column(Float)
    unit = Column(String)
    dimensions = Column(JSON)  # e.g., {"region": "North", "warehouse_id": 1}
    captured_at = Column(DateTime, default=datetime.utcnow)
