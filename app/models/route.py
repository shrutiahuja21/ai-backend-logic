from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    origin = Column(String, index=True)
    destination = Column(String, index=True)
    distance = Column(Float)
    estimated_duration = Column(Float)  # in minutes
    optimized_path = Column(JSON)  # List of coordinates or waypoints
    created_at = Column(DateTime, default=datetime.utcnow)

    waypoints = relationship("Waypoint", back_populates="route")

class Waypoint(Base):
    __tablename__ = "waypoints"

    id = Column(Integer, primary_key=True, index=True)
    route_id = Column(Integer, ForeignKey("routes.id"))
    address = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    sequence = Column(Integer)

    route = relationship("Route", back_populates="waypoints")
