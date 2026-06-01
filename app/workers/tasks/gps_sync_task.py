from app.workers.celery_app import celery_app
from app.cache.keys import GPS_UPDATES
import redis
from app.core.config import settings
import json
import logging

logger = logging.getLogger(__name__)

# Sync Redis client for Celery workers
sync_redis = redis.from_url(settings.REDIS_URL, decode_responses=True)

@celery_app.task
def sync_gps_data():
    """Runs every 30 seconds via Celery Beat"""
    # Mock fetching vehicles from an external GPS provider
    mock_vehicles = [
        {"id": "V001", "lat": 19.0760, "lng": 72.8777, "speed": 45, "timestamp": "2024-06-01T12:00:00Z"},
        {"id": "V002", "lat": 28.6139, "lng": 77.2090, "speed": 60, "timestamp": "2024-06-01T12:00:05Z"}
    ]
    
    for v in mock_vehicles:
        data = {
            "vehicle_id": v["id"],
            "lat": v["lat"],
            "lng": v["lng"],
            "speed": v["speed"],
            "timestamp": v["timestamp"]
        }
        # Publish to Redis → WebSocket picks it up
        sync_redis.publish(GPS_UPDATES, json.dumps(data))
    
    return f"Synced {len(mock_vehicles)} vehicles"
