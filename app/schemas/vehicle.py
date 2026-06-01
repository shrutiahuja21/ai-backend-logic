from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class FuelLogBase(BaseModel):
    fuel_amount: Optional[float] = None
    cost: Optional[float] = None
    timestamp: Optional[datetime] = None

class FuelLogCreate(FuelLogBase):
    fuel_amount: float
    cost: float

class FuelLog(FuelLogBase):
    id: int
    vehicle_id: int

    class Config:
        from_attributes = True

class DriverBase(BaseModel):
    name: Optional[str] = None
    license_number: Optional[str] = None
    phone_number: Optional[str] = None
    is_active: Optional[bool] = True

class DriverCreate(DriverBase):
    name: str
    license_number: str
    phone_number: str

class Driver(DriverBase):
    id: int
    vehicle_id: Optional[int] = None

    class Config:
        from_attributes = True

class VehicleBase(BaseModel):
    plate_number: Optional[str] = None
    vehicle_type: Optional[str] = None
    capacity_weight: Optional[float] = None
    capacity_volume: Optional[float] = None
    current_status: Optional[str] = "idle"
    last_gps_latitude: Optional[float] = None
    last_gps_longitude: Optional[float] = None
    last_sync_at: Optional[datetime] = None

class VehicleCreate(VehicleBase):
    plate_number: str
    vehicle_type: str

class VehicleUpdate(VehicleBase):
    pass

class Vehicle(VehicleBase):
    id: int
    drivers: List[Driver] = []
    fuel_logs: List[FuelLog] = []

    class Config:
        from_attributes = True

class DriverRead(Driver):
    pass

class VehicleRead(Vehicle):
    pass
