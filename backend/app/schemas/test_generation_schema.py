from typing import List

from pydantic import BaseModel, Field


class TestGenerationRequest(BaseModel):
    file_path: str = Field(..., description="Relative path of the selected source file")
    framework: str = Field(default="pytest", description="Target test framework: pytest, unittest, Jest, JUnit")
    prompt: str = Field(default="Generate focused tests for the selected file.", description="Optional guidance for the generator")


class TestGenerationResponse(BaseModel):
    status: str = Field(default="success")
    project_id: str
    file_path: str
    language: str
    framework: str
    code: str
    confidence: str
    sources: List[dict]
