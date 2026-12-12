from fastapi import APIRouter
from app.api.routes.findings import router as findings_router

api_router = APIRouter()
api_router.include_router(findings_router)
