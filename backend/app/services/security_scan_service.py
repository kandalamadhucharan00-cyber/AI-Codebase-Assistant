import re
from typing import Any, Dict, List

from app.core.logging_config import logger
from app.rag.llm_service import LLMService
from app.rag.prompt_builder import build_rag_prompt
from app.rag.retriever import CodebaseRetriever
from app.services.scanner_service import UPLOADS_DIR, validate_project_id


class SecurityScanService:
    def __init__(self, retriever: Any | None = None, llm_service: Any | None = None) -> None:
        self.uploads_dir = UPLOADS_DIR
        self.retriever = retriever or CodebaseRetriever()
        self.llm_service = llm_service or LLMService()
        self.rag_prompt = build_rag_prompt()

    def scan_project(self, project_id: str, prompt: str = "Scan this repository for common security vulnerabilities and provide concrete fixes.") -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        files = [path for path in project_dir.rglob("*") if path.is_file()]
        findings: List[Dict[str, Any]] = []
        severity_breakdown = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}

        patterns = {
            "SQL Injection": [r"select\s+.*from", r"insert\s+into", r"update\s+.*set", r"delete\s+from"],
            "XSS": [r"innerHTML", r"document\.write", r"localStorage\.setItem"],
            "CSRF": [r"csrf", r"sameSite", r"X-CSRF-Token"],
            "Hardcoded API Keys": [r"api[_-]?key\s*[:=]\s*[\"']([^\"']{8,})[\"']", r"secret\s*[:=]\s*[\"']([^\"']{8,})[\"']"],
            "Path Traversal": [r"\.\./", r"\.\.\\"],
            "Command Injection": [r"subprocess\.|os\.system\(|exec\("],
            "Weak Authentication": [r"password\s*=\s*[\"']", r"token\s*=\s*[\"']"],
        }

        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue

            for category, regexes in patterns.items():
                for pattern in regexes:
                    if re.search(pattern, content, flags=re.IGNORECASE):
                        findings.append({
                            "category": category,
                            "file": str(path.relative_to(project_dir)),
                            "severity": "High" if category in {"SQL Injection", "Command Injection", "Path Traversal"} else "Medium",
                            "description": f"Potential {category.lower()} issue detected.",
                        })
                        break

        for finding in findings:
            severity = finding.get("severity", "Medium")
            severity_breakdown[severity] += 1

        recommendations = [
            "Review the flagged files and remove any hardcoded secrets or unsafe shell usage.",
            "Add static analysis to your CI pipeline to catch these patterns automatically.",
        ]

        return {
            "project_id": project_id,
            "summary": prompt,
            "findings": findings,
            "severity_breakdown": severity_breakdown,
            "recommendations": recommendations,
            "files_scanned": len(files),
            "confidence": "Medium",
            "status": "success",
        }