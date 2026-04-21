from app.tasks.celery_app import celery_app
from app.core.database import SessionLocal
from app.models.target import Target
from app.services.monitor_logic import run_target_check

from datetime import datetime, timedelta, timezone


@celery_app.task
def enqueue_due_target_checks():
    db = SessionLocal()
    try:
        now = datetime.now(timezone.utc)

        targets = db.query(Target).filter(Target.is_active == True).all()

        queued_count = 0

        for target in targets:
            if target.updated_at is None:
                run_target_check_task.delay(target.id)
                queued_count += 1
                continue

            # Temporary simple logic:
            # if enough time has passed since updated_at, queue a check
            last_reference_time = target.updated_at or target.created_at
            if now - last_reference_time >= timedelta(seconds=target.check_interval_seconds):
                run_target_check_task.delay(target.id)
                queued_count += 1

        return {"queued_count": queued_count}
    finally:
        db.close()


@celery_app.task
def run_target_check_task(target_id: int):
    db = SessionLocal()
    try:
        target = db.query(Target).filter(Target.id == target_id).first()
        if not target or not target.is_active:
            return {"status": "skipped", "reason": "Target not found or inactive"}

        result = run_target_check(db, target)

        return {
            "status": result.status,
            "target_id": result.target_id,
            "check_result_id": result.id,
            "http_status_code": result.http_status_code,
            "response_time_ms": result.response_time_ms,
            "error_message": result.error_message,
        }
    finally:
        db.close()