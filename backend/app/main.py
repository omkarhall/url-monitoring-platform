import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes_targets import router as targets_router
from app.api.routes_checks import router as checks_router
from app.api.routes_incidents import router as incidents_router
from app.core.database import Base, engine

from app.models.target import Target
from app.models.check_result import CheckResult
from app.models.incident import Incident

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Monitoring Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(targets_router)
app.include_router(checks_router)
app.include_router(incidents_router)


@app.get("/")
def read_root():
    return {"message": "URL Monitoring Platform API is running"}