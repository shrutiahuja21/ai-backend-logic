from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class ZoneBase(BaseModel):
    name: Optional[str] = None
    zone_type: Optional[str] = None
    current_utilisation: Optional[float] = 0.0

class ZoneCreate(ZoneBase):
    name: str
    zone_type: str

class Zone(ZoneBase):
    id: int
    warehouse_id: int

    class Config:
        from_attributes = True

class WarehouseBase(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    total_capacity: Optional[float] = None

class WarehouseCreate(WarehouseBase):
    name: str
    location: str

class Warehouse(WarehouseBase):
    id: int
    zones: List[Zone] = []

    class Config:
        from_attributes = True

class ZoneUtilisation(BaseModel):
    zone_id: int
    utilisation_percentage: float
    timestamp: datetime

class PickStats(BaseModel):
    total_picks: int
    average_pick_time: float
    top_zones: List[str]
