from app.workers.celery_app import celery_app

@celery_app.task
def supplier_risk():
    pass
