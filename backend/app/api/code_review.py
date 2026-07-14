from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.services.code_review_service import CodeReviewService

router = APIRouter()
code_review_service = CodeReviewService()


@router.get(
    "/project/{project_id}/review",
    status_code=status.HTTP_200_OK,
    summary="Generate an AI-oriented code review report",
)
async def get_project_code_review(project_id: str):
    try:
        return code_review_service.review_project(project_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Code review failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Code review failed") from exc
