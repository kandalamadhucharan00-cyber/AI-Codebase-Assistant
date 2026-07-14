from typing import Any, Dict, List

from pydantic import BaseModel, Field


class UniversalSearchRequest(BaseModel):
    project_id: str = Field(..., description="Project identifier")
    query: str = Field(..., description="Search query")
    search_types: List[str] = Field(default_factory=lambda: ["files", "functions", "classes", "variables", "comments", "markdown", "configuration"], description="Set of search categories")


class UniversalSearchItem(BaseModel):
    id: str
    file_path: str
    snippet: str
    score: float
    search_type: str
    start_line: int
    end_line: int


class UniversalSearchResponse(BaseModel):
    status: str
    project_id: str
    query: str
    results: List[UniversalSearchItem]
    counts: Dict[str, int]
