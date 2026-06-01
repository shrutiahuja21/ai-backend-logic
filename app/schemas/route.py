from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class WaypointBase(BaseModel):
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    sequence: Optional[int] = None

class WaypointCreate(WaypointBase):
    address: str
    latitude: float
    longitude: float
    sequence: int

class Waypoint(WaypointBase):
    id: int
    route_id: int

    class Config:
        from_attributes = True

class RouteBase(BaseModel):
    origin: Optional[str] = None
    destination: Optional[str] = None
    distance: Optional[float] = None
    estimated_duration: Optional[float] = None
    optimized_path: Optional[dict] = None

class RouteCreate(RouteBase):
    origin: str
    destination: str

class RouteUpdate(RouteBase):
    pass

class Route(RouteBase):
    id: int
    created_at: datetime
    waypoints: List[Waypoint] = []

    class Config:
        from_attributes = True

class ETAPrediction(BaseModel):
    route_id: int
    estimated_arrival: datetime
    confidence_score: float
