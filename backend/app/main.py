from fastapi import FastAPI

from app.core.database import Base, engine
from app.api.routes_targets import router as targets_router
from app.models.target import Target  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Monitoring Platform")

app.include_router(targets_router)

@app.get("/")
def read_root():
    return {"message": "URL Monitoring Platform API is running"}