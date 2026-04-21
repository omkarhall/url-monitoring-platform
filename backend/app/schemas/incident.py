from datetime import datetime
from pydantic import BaseModel


class IncidentResponse(BaseModel):
    id: int
    target_id: int
    started_at: datetime
    resolved_at: datetime | None = None
    status: str
    failure_count: int

    class Config:
        from_attributes = True