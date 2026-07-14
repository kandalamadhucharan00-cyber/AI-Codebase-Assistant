from typing import List

from pydantic import BaseModel, Field


class SecurityScanRequest(BaseModel):
    prompt: str = Field(default="Scan this repository for common security vulnerabilities and provide concrete fixes.", description="Optional user prompt for the scan")


class SecurityFinding(BaseModel):
    category: str
    severity: str
    title: str
    details: str
    file_path: str
    recommendation: str


class SecurityScanResponse(BaseModel):
    status: str = Field(default="success")
    project_id: str
    summary: str
    findings: List[SecurityFinding]
    severity_breakdown: dict
    recommendations: List[str]
    files_scanned: int
    confidence: str
