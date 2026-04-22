from datetime import datetime, timedelta, timezone
import logging

import httpx

from app.core.database import SessionLocal
from app.models.target import Target
from app.services.monitor_logic import run_target_check, record_failed_check_from_exception
from app.tasks.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, max_retries=3)
def run_target_check_task(self, target_id: int):
    db = SessionLocal()
    try:
        logger.info(f"Starting check task for target_id={target_id}")

        target = db.query(Target).filter(Target.id == target_id).first()

        if not target or not target.is_active:
            logger.warning(f"Skipping check for target_id={target_id}: not found or inactive")
            return {
                "status": "skipped",
                "reason": "Target not found or inactive",
                "target_id": target_id,
            }

        try:
            result = run_target_check(db, target)

            logger.info(
                f"Completed check for target_id={target_id} "
                f"status={result.status} "
                f"http_status_code={result.http_status_code} "
                f"response_time_ms={result.response_time_ms}"
            )

            return {
                "status": result.status,
                "target_id": result.target_id,
                "check_result_id": result.id,
                "http_status_code": result.http_status_code,
                "response_time_ms": result.response_time_ms,
                "error_message": result.error_message,
            }

        except (httpx.ConnectError, httpx.ReadTimeout, httpx.ConnectTimeout, httpx.RequestError) as exc:
            logger.warning(
                f"Retryable error for target_id={target_id}, retry={self.request.retries}, error={exc}"
            )

            if self.request.retries < self.max_retries:
                raise self.retry(exc=exc, countdown=10)

            logger.error(
                f"Max retries exceeded for target_id={target_id}. Recording failure. Error={exc}"
            )

            result = record_failed_check_from_exception(db, target, exc)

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
                logger.info(f"Queueing first check for target_id={target.id}")
                run_target_check_task.delay(target.id)
                queued_count += 1
                continue

            next_due_time = target.last_checked_at + timedelta(
                seconds=target.check_interval_seconds
            )

            if now >= next_due_time:
                logger.info(
                    f"Queueing scheduled check for target_id={target.id}, "
                    f"last_checked_at={target.last_checked_at}, "
                    f"interval={target.check_interval_seconds}"
                )
                run_target_check_task.delay(target.id)
                queued_count += 1

        logger.info(f"Scheduler queued {queued_count} target checks")
        return {"queued_count": queued_count}
    finally:
        db.close()