from fastapi import APIRouter
from app.api.v1.endpoints import auth, shipments, routes, fleet, warehouse, inventory, suppliers, demand, delays, analytics, copilot
from app.api.v1.websockets import gps_feed, alerts_feed, shipment_updates

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(shipments.router, prefix="/shipments", tags=["shipments"])
api_router.include_router(routes.router, prefix="/routes", tags=["routes"])
api_router.include_router(fleet.router, prefix="/fleet", tags=["fleet"])
api_router.include_router(warehouse.router, prefix="/warehouse", tags=["warehouse"])
api_router.include_router(inventory.router, prefix="/inventory", tags=["inventory"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(demand.router, prefix="/demand", tags=["demand"])
api_router.include_router(delays.router, prefix="/delays", tags=["delays"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
api_router.include_router(copilot.router, prefix="/copilot", tags=["copilot"])

# Websockets
api_router.include_router(gps_feed.router, prefix="/ws")
api_router.include_router(alerts_feed.router, prefix="/ws")
api_router.include_router(shipment_updates.router, prefix="/ws")
