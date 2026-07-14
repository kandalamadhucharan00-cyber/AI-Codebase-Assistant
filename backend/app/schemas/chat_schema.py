from pydantic import BaseModel, Field
from typing import List

class SourceReference(BaseModel):
    """
    Source code file reference citation details.
    """
    file: str = Field(..., description="Relative path of the source file")
    language: str = Field(..., description="Programming language of the file")
    start_line: int = Field(..., description="Start line of the retrieved context block")
    end_line: int = Field(..., description="End line of the retrieved context block")

class ChatRequest(BaseModel):
    """
    Pydantic schema representing user chat question inputs.
    """
    project_id: str = Field(..., description="UUID of the software project codebase to query")
    question: str = Field(..., description="Natural language question about the codebase")

    class Config:
        json_schema_extra = {
            "example": {
                "project_id": "e4b50cde-0c33-4f93-9c88-bb736c4b22f0",
                "question": "Where is the login logic located?"
            }
        }

class ChatResponse(BaseModel):
    """
    Pydantic schema representing the RAG pipeline's response answers and citations.
    """
    status: str = Field("success", description="Status of the request")
    answer: str = Field(..., description="LLM generated answer based strictly on codebase context")
    sources: List[SourceReference] = Field(..., description="Source code citations used to answer")
    retrieved_chunks: int = Field(..., description="Number of semantic chunks retrieved and analyzed")
    confidence: str = Field(..., description="Confidence score of the similarity match: High, Medium, Low")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "answer": "The login logic is located in `backend/auth.py`...",
                "sources": [
                    {
                        "file": "backend/auth.py",
                        "language": "Python",
                        "start_line": 25,
                        "end_line": 63
                    }
                ],
                "retrieved_chunks": 5,
                "confidence": "High"
            }
        }
