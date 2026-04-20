from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.target import Target
from app.schemas.target import TargetCreate, TargetResponse

router = APIRouter(prefix="/targets", tags=["targets"])

@router.post("/", response_model=TargetResponse)
def create_target(target: TargetCreate, db: Session = Depends(get_db)):
    existing_target = db.query(Target).filter(Target.url == str(target.url)).first()
    if existing_target:
        raise HTTPException(status_code=400, detail="Target with this URL already exists")
    
    new_target = Target(
        name = target.name,
        url = str(target.url),
        method = target.method,
        expected_status_code = target.expected_status_code,
        check_interval_seconds = target.check_interval_seconds,
        is_active = target.is_active,
    )
    db.add(new_target)
    db.commit()
    db.refresh(new_target)
    return new_target

@router.get("/", response_model=list[TargetResponse])
def list_targets(db: Session = Depends(get_db)):
    return db.query(Target).all()

@router.get("/{target_id}", response_model=TargetResponse)
def get_target(target_id: int, db: Session = Depends(get_db)):
    target = db.query(Target).filter(Target.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")
    return target
