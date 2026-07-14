from typing import List

from pydantic import BaseModel, Field


class CodeReviewRequest(BaseModel):
    file_path: str = Field(..., description="Relative path of the file within the uploaded project")
    prompt: str = Field(default="Review this file for maintainability, security, performance, and refactoring.", description="Optional user prompt guiding the review")


class CodeReviewResponse(BaseModel):
    status: str = Field(default="success")
    project_id: str
    file_path: str
    language: str
    summary: str
    code_quality: List[str]
    security_vulnerabilities: List[str]
    performance_issues: List[str]
    duplicate_code: List[str]
    naming_improvements: List[str]
    best_practices: List[str]
    design_pattern_suggestions: List[str]
    refactored_code: str
    confidence: str
