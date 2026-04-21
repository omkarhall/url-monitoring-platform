from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "url_monitor_tasks",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "enqueue-due-target-checks-every-minute": {
            "task": "app.tasks.monitor_tasks.enqueue_due_target_checks",
            "schedule": 60.0,
        },
    },
)

import app.tasks.monitor_tasks