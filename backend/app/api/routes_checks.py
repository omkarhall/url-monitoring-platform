from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.target import Target
from app.models.check_result import CheckResult
from app.schemas.check_result import CheckResultResponse
from app.services.monitor_logic import run_target_check

router = APIRouter(tags=["checks"])


@router.post("/targets/{target_id}/check-now", response_model=CheckResultResponse)
def check_target_now(target_id: int, db: Session = Depends(get_db)):
    target = db.query(Target).filter(Target.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")

    if not target.is_active:
        raise HTTPException(status_code=400, detail="Target is inactive")

    return run_target_check(db, target)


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