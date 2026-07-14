from pydantic import BaseModel, Field
from typing import Any, Dict, List


class GitHubImportRequest(BaseModel):
    repository_url: str = Field(..., description="Public GitHub repository URL")


class GitHubImportResponse(BaseModel):
    status: str = Field(..., description="Operation status")
    project_id: str = Field(..., description="Generated project identifier")
    repository: str = Field(..., description="Repository name")
    owner: str = Field(..., description="Repository owner")
    message: str = Field(..., description="Detailed status message")


class ArchitectureAnalysisResponse(BaseModel):
    status: str = Field(default="success")
    project_name: str
    frameworks: List[str]
    languages: Dict[str, int]
    folders: List[str]
    entry_points: List[str]
    api_endpoints: List[Dict[str, Any]]
    database_files: List[str]
    authentication: List[str]
    configuration_files: List[str]
    largest_files: List[Dict[str, Any]]
    architecture_summary: str
    dependency_graph: List[Dict[str, str]]
    import_graph: List[Dict[str, str]]
    module_graph: List[Dict[str, str]]
    call_graph: List[Dict[str, str]]
    api_graph: List[Dict[str, str]]
    graphs: Dict[str, str]
    mermaid_diagram: str
    code_metrics: Dict[str, int]
    statistics: Dict[str, Any]
    folder_tree: str
