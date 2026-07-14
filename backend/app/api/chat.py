from fastapi import APIRouter, HTTPException, status
from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.chat_service import ChatService
from app.core.logging_config import logger

router = APIRouter()

# Instantiate ChatService singleton or reusable container
chat_service = ChatService()

@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
    summary="Ask a question about the indexed project codebase",
    description="Analyzes the project codebase using semantic retrieval and answers using Google Gemini 2.5 Flash."
)
async def chat_with_codebase(request: ChatRequest):
    """
    HTTP POST endpoint to chat with the indexed codebase context.
    """
    # 1. Validate Question input parameter
    if not request.question or not request.question.strip():
        logger.warning("Rejected chat query: question field is empty or contains only whitespace.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Question"
        )
        
    try:
        response = chat_service.answer_question(
            project_id=request.project_id,
            question=request.question
        )
        return response
    except ValueError as ve:
        # Invalid project ID UUID format
        logger.warning(f"Chat request rejected: {ve}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid project"
        )
    except FileNotFoundError as fnfe:
        # Project folder missing under uploads
        logger.warning(f"Chat target folder missing: {fnfe}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    except RuntimeError as re:
        # Gemini API error
        logger.error(f"Gemini API execution error: {re}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Gemini API Error"
        )
    except Exception as e:
        logger.exception(f"Unexpected exception during RAG retrieval: {e}")
        # Map general exceptions to database/retriever error
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Retriever Error"
        )
