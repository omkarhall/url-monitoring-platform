from datetime import datetime
from pydantic import BaseModel, HttpUrl


class TargetBase(BaseModel):
    name: str
    url: HttpUrl
    method: str = "GET"
    expected_status_code: int = 200
    check_interval_seconds: int = 60
    is_active: bool = True


class TargetCreate(TargetBase):
    pass


class TargetResponse(TargetBase):
    id: int
    created_at: datetime
    updated_at: datetime
    last_checked_at: datetime | None = None

    class Config:
        from_attributes = True