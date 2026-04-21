from datetime import datetime
from pydantic import BaseModel


class CheckResultResponse(BaseModel):
    id: int
    target_id: int
    checked_at: datetime
    status: str
    http_status_code: int | None = None
    response_time_ms: int | None = None
    error_message: str | None = None

    class Config:
        from_attributes = True