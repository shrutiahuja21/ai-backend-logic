GPS_UPDATES = "gps_updates"
SHIPMENT_ALERTS = "shipment_alerts"
SHIPMENT_UPDATES = "shipment_updates"

def get_daily_kpi_key(target_date: str) -> str:
    return f"daily_kpis:{target_date}"
