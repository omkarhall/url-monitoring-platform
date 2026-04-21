from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Target(Base):
    __tablename__ = "targets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    url = Column(String, nullable=False, unique=True)
    method = Column(String, nullable=False, default="GET")
    expected_status_code = Column(Integer, nullable=False, default=200)
    check_interval_seconds = Column(Integer, nullable=False, default=60)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    last_checked_at = Column(DateTime(timezone=True), nullable=True)

    check_results = relationship(
        "CheckResult",
        back_populates="target",
        cascade="all, delete-orphan",
    )
    incidents = relationship(
        "Incident",
        back_populates="target",
        cascade="all, delete-orphan",
    )