from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.refactoring_schema import RefactoringRequest, RefactoringResponse
from app.services.refactoring_service import RefactoringAssistantService

router = APIRouter()
refactoring_service = RefactoringAssistantService()


@router.post(
    "/projects/{project_id}/refactor",
    response_model=RefactoringResponse,
    status_code=status.HTTP_200_OK,
    summary="Refactor code snippets with AI guidance",
)
async def refactor_code(project_id: str, payload: RefactoringRequest):
    try:
        return refactoring_service.refactor_code(
            project_id=project_id,
            code=payload.code,
            request_text=payload.request_text,
        )
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Refactoring failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Refactoring failed") from exc
