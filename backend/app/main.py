from fastapi import FastAPI
from app.api.router import api_router
from app.core.config import settings
from app.core.database import Base, engine
from app.models import Finding  # noqa: F401 - registers ORM metadata

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
def create_tables_for_mvp():
    # Temporary bootstrap for the first MVP iteration.
    # Replace with Alembic migrations before publishing v1.0.
    Base.metadata.create_all(bind=engine)

@app.get("/health", tags=["health"])
def health():
    return {"status": "ok", "service": "vulnpilot"}
def root():
    return {
        "application": "VulnPilot",
        "version": "0.1.0",
        "status": "running",
        "documentation": "/docs",
        "health": "/health"
    }

