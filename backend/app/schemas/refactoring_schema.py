from typing import Any, Dict, List

from pydantic import BaseModel, Field


class RefactoringRequest(BaseModel):
    code: str = Field(..., description="Code snippet or function/class to improve")
    request_text: str = Field(..., description="Refactoring request such as improve readability or follow SOLID principles")


class RefactoringResponse(BaseModel):
    status: str = Field(default="success")
    project_id: str
    request_text: str
    improved_code: str
    changes: List[Dict[str, Any]]
    comparison: str
    highlights: List[str]
