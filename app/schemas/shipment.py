from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.shipment import ShipmentStatus


class ShipmentBase(BaseModel):
    tracking_number: Optional[str] = None
    origin: Optional[str] = None
    destination: Optional[str] = None
    status: Optional[ShipmentStatus] = ShipmentStatus.PENDING
    weight: Optional[float] = None
    estimated_delivery: Optional[datetime] = None


class ShipmentCreate(ShipmentBase):
    tracking_number: str
    origin: str
    destination: str


class ShipmentUpdate(ShipmentBase):
    pass


class Shipment(ShipmentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
