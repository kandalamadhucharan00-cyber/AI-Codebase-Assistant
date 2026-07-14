from fastapi import APIRouter, HTTPException, status
from app.services.indexing_service import run_project_indexing
from app.schemas.indexing_schema import IndexingResponse
from app.core.logging_config import logger

router = APIRouter()

@router.post(
    "/index/{project_id}",
    response_model=IndexingResponse,
    status_code=status.HTTP_200_OK,
    summary="Index codebase source code into ChromaDB",
    description="Locates the scanned files, chunks the content, computes embeddings, and persists them."
)
async def index_project(project_id: str):
    """
    HTTP POST endpoint to run chunking and local embedding storage for a codebase.
    """
    try:
        response = run_project_indexing(project_id)
        return response
    except ValueError as ve:
        logger.warning(f"Indexing request rejected: {ve}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid project"
        )
    except FileNotFoundError as fnfe:
        logger.warning(f"Indexing target folder missing: {fnfe}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    except Exception as e:
        logger.exception(f"Unexpected exception during indexing of project {project_id}: {e}")
        err_msg = str(e).lower()
        if "chroma" in err_msg or "sqlite" in err_msg:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Vector database error"
            )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Embedding generation failed"
        )
