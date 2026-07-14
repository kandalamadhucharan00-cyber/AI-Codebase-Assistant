from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.search_schema import UniversalSearchRequest, UniversalSearchResponse
from app.services.search_service import UniversalSearchService

router = APIRouter()
search_service = UniversalSearchService()


@router.post(
    "/projects/{project_id}/search",
    response_model=UniversalSearchResponse,
    status_code=status.HTTP_200_OK,
    summary="Run vector-based universal search across the indexed project",
)
async def search_project(project_id: str, payload: UniversalSearchRequest):
    try:
        return search_service.search(project_id=project_id, query=payload.query, search_types=payload.search_types)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid search request") from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except Exception as exc:
        logger.exception(f"Universal search failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Search failed") from exc
