from typing import Any, Dict, List

from pydantic import BaseModel, Field


class RepositorySummaryResponse(BaseModel):
    status: str = Field(..., description="Operation status")
    project_id: str = Field(..., description="Project identifier")
    project_name: str = Field(..., description="Project name")
    project_purpose: str = Field(..., description="Inferred project purpose")
    folder_structure: List[str] = Field(..., description="Folder structure")
    technologies: List[str] = Field(..., description="Detected technologies")
    frameworks: List[str] = Field(..., description="Detected frameworks")
    database: List[str] = Field(..., description="Detected database references")
    authentication: List[str] = Field(..., description="Detected authentication references")
    api_endpoints: List[Dict[str, Any]] = Field(..., description="Detected API endpoints")
    main_classes: List[str] = Field(..., description="Detected classes")
    main_functions: List[str] = Field(..., description="Detected functions")
    overall_architecture: str = Field(..., description="Architecture summary")
    markdown: str = Field(..., description="Export-ready markdown summary")
