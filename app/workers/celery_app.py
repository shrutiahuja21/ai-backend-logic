from celery import Celery
from app.core.config import settings
from app.workers.beat_schedule import CELERYBEAT_SCHEDULE

celery_app = Celery("worker", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

celery_app.conf.update(
    task_routes={
        "app.workers.tasks.*": "main-queue",
    },
    beat_schedule=CELERYBEAT_SCHEDULE,
    timezone='UTC',
    enable_utc=True,
)

celery_app.autodiscover_tasks([
    "app.workers.tasks.demand_forecast_task",
    "app.workers.tasks.delay_prediction_task",
    "app.workers.tasks.route_optimisation_task",
    "app.workers.tasks.supplier_risk_task",
    "app.workers.tasks.inventory_alert_task",
    "app.workers.tasks.gps_sync_task",
    "app.workers.tasks.notification_task",
])
