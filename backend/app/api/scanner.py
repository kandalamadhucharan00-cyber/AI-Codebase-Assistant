from fastapi import APIRouter, HTTPException, status
from app.services.scanner_service import run_project_scan
from app.schemas.scanner_schema import ScanResponse
from app.core.logging_config import logger

router = APIRouter()

@router.post(
    "/scan/{project_id}",
    response_model=ScanResponse,
    status_code=status.HTTP_200_OK,
    summary="Scan codebase directories and extract source files",
    description="Traverses the project's folder, filtering files and extracting metadata ready for indexing."
)
async def scan_project(project_id: str):
    """
    HTTP POST endpoint for triggering a codebase directory scan.
    """
    try:
        results = run_project_scan(project_id)
        return results
    except ValueError as ve:
        # Catch validation error (invalid UUID format)
        logger.warning(f"Scan request rejected: {ve}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid project ID"
        )
    except FileNotFoundError as fnfe:
        # Catch directory missing error
        logger.warning(f"Scan target folder missing: {fnfe}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    except Exception as e:
        logger.exception(f"Unexpected exception during scanning of project {project_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected scanning error"
        )
