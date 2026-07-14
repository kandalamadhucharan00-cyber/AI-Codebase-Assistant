from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.github_import_schema import ArchitectureAnalysisResponse, GitHubImportRequest, GitHubImportResponse
from app.services.github_import_service import GitHubImportError, GitHubImportService
from app.services.architecture_service import ArchitectureService

router = APIRouter()
github_import_service = GitHubImportService()
architecture_service = ArchitectureService()


@router.post(
    "/import/github",
    response_model=GitHubImportResponse,
    status_code=status.HTTP_200_OK,
    summary="Import a public GitHub repository into the workspace",
)
async def import_github_repository(request: GitHubImportRequest):
    try:
        result = github_import_service.import_repository(request.repository_url)
        return GitHubImportResponse(**result)
    except GitHubImportError as exc:
        logger.warning(f"GitHub import failed: {exc}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception(f"Unexpected GitHub import error: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="GitHub import failed") from exc


@router.get(
    "/project/{project_id}/architecture",
    response_model=ArchitectureAnalysisResponse,
    status_code=status.HTTP_200_OK,
    summary="Analyze a project's architecture",
)
async def get_project_architecture(project_id: str):
    try:
        result = architecture_service.analyze_project(project_id)
        return ArchitectureAnalysisResponse(**result)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Architecture analysis failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Architecture generation failed") from exc
