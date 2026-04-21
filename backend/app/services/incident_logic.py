from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.models.incident import Incident


def get_open_incident_for_target(db: Session, target_id: int):
    return (
        db.query(Incident)
        .filter(Incident.target_id == target_id, Incident.status == "open")
        .first()
    )


def handle_failed_check(db: Session, target_id: int):
    open_incident = get_open_incident_for_target(db, target_id)

    if open_incident:
        open_incident.failure_count += 1
    else:
        new_incident = Incident(
            target_id=target_id,
            status="open",
            failure_count=1,
        )
        db.add(new_incident)

    db.commit()


def handle_successful_check(db: Session, target_id: int):
    open_incident = get_open_incident_for_target(db, target_id)

    if open_incident:
        open_incident.status = "resolved"
        open_incident.resolved_at = datetime.now(timezone.utc)
        db.commit()