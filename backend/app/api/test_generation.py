from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.test_generation_schema import TestGenerationRequest, TestGenerationResponse
from app.services.test_generation_service import TestGenerationService

router = APIRouter()
test_generation_service = TestGenerationService()


@router.post(
    "/projects/{project_id}/tests",
    response_model=TestGenerationResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate AI-powered tests for a selected source file",
)
async def generate_project_tests(project_id: str, payload: TestGenerationRequest):
    try:
        return test_generation_service.generate_tests(
            project_id=project_id,
            file_path=payload.file_path,
            framework=payload.framework,
            prompt=payload.prompt,
        )
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project or source file not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Test generation failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Test generation failed") from exc
