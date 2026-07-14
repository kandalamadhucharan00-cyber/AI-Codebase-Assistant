from typing import List

from pydantic import BaseModel, Field


class DocumentationRequest(BaseModel):
    documentation_types: List[str] = Field(
        default=["README"],
        description="Requested documentation outputs such as README, API, Folder, Class, Function, Architecture",
    )
    prompt: str = Field(
        default="Generate concise, developer-friendly documentation.",
        description="Optional guidance for the documentation generator",
    )


class DocumentationResponse(BaseModel):
    status: str = Field(default="success")
    project_id: str
    documentation_types: List[str]
    markdown: str
    confidence: str
    sources: List[dict]
