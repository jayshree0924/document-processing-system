from celery import Celery

celery = Celery(
    "worker",
    broker="redis://localhost:6380/0",
    backend="redis://localhost:6380/0"
)

import app.workers.celery_worker