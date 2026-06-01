from typing import List, Optional, Any
from pydantic import BaseModel
from datetime import datetime

class CostRecordBase(BaseModel):
    category: Optional[str] = None
    amount: Optional[float] = None
    currency: Optional[str] = "USD"
    recorded_at: Optional[datetime] = None
    metadata_json: Optional[dict] = None

class CostRecord(CostRecordBase):
    id: int

    class Config:
        from_attributes = True

class KPISnapshotBase(BaseModel):
    name: Optional[str] = None
    value: Optional[float] = None
    unit: Optional[str] = None
    dimensions: Optional[dict] = None
    captured_at: Optional[datetime] = None

class KPIRead(KPISnapshotBase):
    id: int

    class Config:
        from_attributes = True

class CostBreakdown(BaseModel):
    total_cost: float
    by_category: dict
    period: str
    currency: str = "USD"
