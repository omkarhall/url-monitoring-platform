import time
from datetime import datetime, timezone

import httpx
from sqlalchemy.orm import Session

from app.models.check_result import CheckResult
from app.models.target import Target
from app.services.incident_logic import handle_failed_check, handle_successful_check


def run_target_check(db: Session, target: Target) -> CheckResult:
    start_time = time.perf_counter()

    try:
        response = httpx.request(
            method=target.method,
            url=target.url,
            timeout=10.0,
        )
        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        is_success = response.status_code == target.expected_status_code

        check_result = CheckResult(
            target_id=target.id,
            status="success" if is_success else "failure",
            http_status_code=response.status_code,
            response_time_ms=elapsed_ms,
            error_message=None,
        )

        db.add(check_result)

        # Count every attempt, including failures, as a real check
        target.last_checked_at = datetime.now(timezone.utc)

        db.commit()
        db.refresh(check_result)

        if is_success:
            handle_successful_check(db, target.id)
        else:
            handle_failed_check(db, target.id)

        return check_result

    except Exception as exc:
        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        check_result = CheckResult(
            target_id=target.id,
            status="failure",
            http_status_code=None,
            response_time_ms=elapsed_ms,
            error_message=str(exc),
        )

        db.add(check_result)

        # Even failed attempts should update last_checked_at
        target.last_checked_at = datetime.now(timezone.utc)

        db.commit()
        db.refresh(check_result)

        handle_failed_check(db, target.id)

        return check_result