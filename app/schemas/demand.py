from typing import Optional
from pydantic import BaseModel
from datetime import date, datetime

class DemandForecastBase(BaseModel):
    sku_id: Optional[int] = None
    forecast_date: Optional[date] = None
    predicted_quantity: Optional[float] = None
    confidence_interval_lower: Optional[float] = None
    confidence_interval_upper: Optional[float] = None
    model_version: Optional[str] = None

class DemandForecastCreate(DemandForecastBase):
    sku_id: int
    forecast_date: date
    predicted_quantity: float

class ForecastRead(DemandForecastBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ForecastRequest(BaseModel):
    sku_id: int
    start_date: date
    end_date: date
    granularity: str = "daily" # daily, weekly, monthly
