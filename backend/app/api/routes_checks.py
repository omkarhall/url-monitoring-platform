from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.target import Target
from app.models.check_result import CheckResult
from app.schemas.check_result import CheckResultResponse
from app.tasks.monitor_tasks import run_target_check_task

from celery.result import AsyncResult
from app.tasks.celery_app import celery_app

router = APIRouter(tags=["checks"])


@router.get("/tasks/{task_id}")
def get_task_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)

    return {
        "task_id": task_id,
        "state": result.state,
        "result": result.result if result.ready() else None,
    }

@router.post("/targets/{target_id}/check-now")
def queue_target_check(target_id: int, db: Session = Depends(get_db)):
    target = db.query(Target).filter(Target.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")

    if not target.is_active:
        raise HTTPException(status_code=400, detail="Target is inactive")

    task = run_target_check_task.delay(target_id)

    return {
        "message": "Check queued successfully",
        "task_id": task.id,
        "target_id": target_id,
    }


@router.get("/targets/{target_id}/checks", response_model=list[CheckResultResponse])
def get_target_checks(target_id: int, db: Session = Depends(get_db)):
    target = db.query(Target).filter(Target.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")

    return (
        db.query(CheckResult)
        .filter(CheckResult.target_id == target_id)
        .order_by(CheckResult.checked_at.desc())
        .all()
    )