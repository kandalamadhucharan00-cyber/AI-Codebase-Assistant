from typing import Any, Dict, List

from pydantic import BaseModel, Field


class ExplainCodeRequest(BaseModel):
    function_name: str = Field(..., description="Name of the function or method to explain")
    code: str = Field(..., description="Code snippet to explain")


class ExplainCodeResponse(BaseModel):
    status: str = Field(default="success")
    project_id: str
    function_name: str
    code: str
    explanation: Dict[str, Any]
    dependencies: List[str]
