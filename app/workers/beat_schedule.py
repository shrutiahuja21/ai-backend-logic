from celery.schedules import crontab

CELERYBEAT_SCHEDULE = {
    # GPS sync every 30 seconds
    "sync-gps": {
        "task": "app.workers.tasks.gps_sync_task.sync_gps_data",
        "schedule": 30.0,
    },
    # Inventory check every 5 minutes
    "check-inventory": {
        "task": "app.workers.tasks.inventory_alert_task.inventory_alert", # Assuming task name
        "schedule": crontab(minute="*/5"),
    },
    # Delay prediction every hour
    "predict-delays": {
        "task": "app.workers.tasks.delay_prediction_task.delay_prediction", # Assuming task name
        "schedule": crontab(minute=0),
    },
    # Daily demand forecast at midnight
    "daily-forecast": {
        "task": "app.workers.tasks.demand_forecast_task.demand_forecast", # Assuming task name
        "schedule": crontab(hour=0, minute=0),
    },
    # Supplier risk refresh at 6 AM daily
    "supplier-risk": {
        "task": "app.workers.tasks.supplier_risk_task.supplier_risk", # Assuming task name
        "schedule": crontab(hour=6, minute=0),
    },
}
