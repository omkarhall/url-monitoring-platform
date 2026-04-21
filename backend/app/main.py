from fastapi import FastAPI

from app.api.routes_targets import router as targets_router
from app.api.routes_checks import router as checks_router
from app.api.routes_incidents import router as incidents_router
from app.core.database import Base, engine

from app.models.target import Target  # noqa: F401
from app.models.check_result import CheckResult  # noqa: F401
from app.models.incident import Incident  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Monitoring Platform")

app.include_router(targets_router)
app.include_router(checks_router)
app.include_router(incidents_router)


@app.get("/")
def read_root():
    return {"message": "URL Monitoring Platform API is running"}