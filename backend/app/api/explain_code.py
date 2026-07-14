from fastapi import APIRouter, HTTPException, status

from app.core.logging_config import logger
from app.schemas.explain_code_schema import ExplainCodeRequest, ExplainCodeResponse
from app.services.explain_code_service import ExplainCodeService

router = APIRouter()
explain_code_service = ExplainCodeService()


@router.post(
    "/projects/{project_id}/explain-code",
    response_model=ExplainCodeResponse,
    status_code=status.HTTP_200_OK,
    summary="Explain a selected function or code snippet",
)
async def explain_selected_code(project_id: str, payload: ExplainCodeRequest):
    try:
        return explain_code_service.explain_code(
            project_id=project_id,
            function_name=payload.function_name,
            code=payload.code,
        )
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid project ID") from exc
    except Exception as exc:
        logger.exception(f"Code explanation failed: {exc}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Code explanation failed") from exc
