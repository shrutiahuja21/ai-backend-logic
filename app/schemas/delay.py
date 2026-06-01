from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class DelayPredictionBase(BaseModel):
    shipment_id: Optional[int] = None
    predicted_delay_minutes: Optional[float] = None
    probability: Optional[float] = None
    reason: Optional[str] = None
    model_version: Optional[str] = None

class DelayPredictionCreate(DelayPredictionBase):
    shipment_id: int
    predicted_delay_minutes: float
    probability: float

class DelayPredictionRead(DelayPredictionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class DelayRootCauseBase(BaseModel):
    shipment_id: Optional[int] = None
    cause_category: Optional[str] = None
    description: Optional[str] = None
    impact_duration_minutes: Optional[int] = None

class DelayRootCauseRead(DelayRootCauseBase):
    id: int
    detected_at: datetime

    class Config:
        from_attributes = True
