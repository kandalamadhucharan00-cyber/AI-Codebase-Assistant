from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.security_scan_schema import SecurityScanRequest, SecurityScanResponse
from app.services.security_scan_service import SecurityScanService

router = APIRouter()
security_scan_service = SecurityScanService()


@router.post(
    "/projects/{project_id}/security-scan",
    response_model=SecurityScanResponse,
    status_code=status.HTTP_200_OK,
    summary="Scan a repository for security vulnerabilities",
)
async def scan_project_security(project_id: str, payload: SecurityScanRequest):
    try:
        return security_scan_service.scan_project(project_id=project_id, prompt=payload.prompt)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Security scan failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Security scan failed") from exc
