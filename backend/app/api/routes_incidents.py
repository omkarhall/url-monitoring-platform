from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.target import Target
from app.models.incident import Incident
from app.schemas.incident import IncidentResponse

router = APIRouter(tags=["incidents"])


@router.get("/targets/{target_id}/incidents", response_model=list[IncidentResponse])
def get_target_incidents(target_id: int, db: Session = Depends(get_db)):
    target = db.query(Target).filter(Target.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")

    return (
        db.query(Incident)
        .filter(Incident.target_id == target_id)
        .order_by(Incident.started_at.desc())
        .all()
    )