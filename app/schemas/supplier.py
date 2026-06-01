from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class RiskScoreBase(BaseModel):
    score: Optional[float] = None
    on_time_delivery_rate: Optional[float] = None
    lead_time_variance: Optional[float] = None
    calculated_at: Optional[datetime] = None

class RiskScore(RiskScoreBase):
    id: int
    supplier_id: int

    class Config:
        from_attributes = True

class RiskEventBase(BaseModel):
    event_type: Optional[str] = None
    description: Optional[str] = None
    severity: Optional[str] = None
    occurred_at: Optional[datetime] = None

class RiskEvent(RiskEventBase):
    id: int
    supplier_id: int

    class Config:
        from_attributes = True

class SupplierBase(BaseModel):
    name: Optional[str] = None
    contact_info: Optional[str] = None
    rating: Optional[float] = None

class SupplierCreate(SupplierBase):
    name: str

class SupplierRiskRead(SupplierBase):
    id: int
    risk_scores: List[RiskScore] = []
    risk_events: List[RiskEvent] = []

    class Config:
        from_attributes = True

class RiskScorecard(BaseModel):
    supplier_name: str
    overall_risk_score: float
    trend: str  # improving, stable, worsening
    key_issues: List[str]
