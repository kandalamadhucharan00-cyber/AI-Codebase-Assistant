from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.repository_summary_schema import RepositorySummaryResponse
from app.services.repository_summary_service import RepositorySummaryService

router = APIRouter()
repository_summary_service = RepositorySummaryService()


@router.get(
    "/project/{project_id}/summary",
    response_model=RepositorySummaryResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate a repository summary for a project",
)
async def get_repository_summary(project_id: str):
    try:
        return repository_summary_service.generate_summary(project_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Repository summary generation failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Repository summary generation failed") from exc
