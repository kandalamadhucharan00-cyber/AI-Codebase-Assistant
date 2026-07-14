from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.documentation_schema import DocumentationRequest, DocumentationResponse
from app.services.documentation_service import DocumentationService

router = APIRouter()
documentation_service = DocumentationService()


@router.post(
    "/projects/{project_id}/documentation",
    response_model=DocumentationResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate AI-powered documentation for a project",
)
async def generate_project_documentation(project_id: str, payload: DocumentationRequest):
    try:
        return documentation_service.generate_documentation(
            project_id=project_id,
            documentation_types=payload.documentation_types,
            prompt=payload.prompt,
        )
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Documentation generation failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Documentation generation failed") from exc
