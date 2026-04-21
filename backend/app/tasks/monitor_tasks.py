from datetime import datetime, timedelta, timezone

from app.core.database import SessionLocal
from app.models.target import Target
from app.services.monitor_logic import run_target_check
from app.tasks.celery_app import celery_app


@celery_app.task
def run_target_check_task(target_id: int):
    db = SessionLocal()
    try:
        target = db.query(Target).filter(Target.id == target_id).first()

        if not target or not target.is_active:
            return {
                "status": "skipped",
                "reason": "Target not found or inactive",
                "target_id": target_id,
            }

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


@celery_app.task
def enqueue_due_target_checks():
    db = SessionLocal()
    try:
        now = datetime.now(timezone.utc)
        targets = db.query(Target).filter(Target.is_active == True).all()

        queued_count = 0

        for target in targets:
            if target.last_checked_at is None:
                run_target_check_task.delay(target.id)
                queued_count += 1
                continue

            next_due_time = target.last_checked_at + timedelta(
                seconds=target.check_interval_seconds
            )

            if now >= next_due_time:
                run_target_check_task.delay(target.id)
                queued_count += 1

        return {"queued_count": queued_count}
    finally:
        db.close()