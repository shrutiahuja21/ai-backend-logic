from fastapi import APIRouter, Depends
from app.services.analytics_service import AnalyticsService
from app.cache.redis_client import redis_client
from app.cache.keys import get_daily_kpi_key
from datetime import date
import json

router = APIRouter()

@router.get("/daily-kpis")
async def get_daily_kpis(target_date: date = date.today()):
    cache_key = get_daily_kpi_key(str(target_date))
    
    # Try cache first
    cached_data = await redis_client.get(cache_key)
    if cached_data:
        return json.loads(cached_data)
    
    service = AnalyticsService()
    kpis = await service.compute_daily_kpis(target_date)
    
    # Cache for 1 hour (3600 seconds)
    await redis_client.setex(cache_key, 3600, json.dumps(kpis))
    
    return kpis
