from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()


@router.get("/health", tags=["System"])
async def get_health():
    """
    Verifies that the API service is active, responsive, and running healthy.
    """
    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME,
        "environment": settings.ENV,
        "version": "1.0.0",
    }


@router.get("/health/live", tags=["System"])
async def get_liveness():
    """Simple liveness endpoint for container orchestration."""
    return {"status": "alive", "service": settings.PROJECT_NAME}


@router.get("/health/ready", tags=["System"])
async def get_readiness():
    """Readiness endpoint for deployment health checks."""
    return {"status": "ready", "service": settings.PROJECT_NAME, "environment": settings.ENV}
