from datetime import date
from sqlalchemy import select, func
from app.models.shipment import Shipment, ShipmentStatus
from app.db.session import SessionLocal

class AnalyticsService:
    async def compute_daily_kpis(self, target_date: date) -> dict:
        async with SessionLocal() as db:
            # Total shipments today
            total_stmt = select(func.count(Shipment.id)).where(
                func.date(Shipment.created_at) == target_date
            )
            total = (await db.execute(total_stmt)).scalar() or 0
            
            # On-time shipments (Delivered shipments that meet criteria)
            on_time_stmt = select(func.count(Shipment.id)).where(
                func.date(Shipment.created_at) == target_date,
                Shipment.status == ShipmentStatus.DELIVERED
            )
            on_time = (await db.execute(on_time_stmt)).scalar() or 0
            
            # Mock other data since they might not be in DB yet
            active_vehicles = 12 # Mock
            cost_per_unit = 15.5 # Mock
            forecast_accuracy = 94.2 # Mock
            
            return {
                "date": str(target_date),
                "total_shipments": total,
                "on_time_delivery_pct": round((on_time / total) * 100, 1) if total else 0,
                "delayed_count": total - on_time,
                "active_vehicles": active_vehicles,
                "cost_per_unit": cost_per_unit,
                "forecast_accuracy": forecast_accuracy
            }
