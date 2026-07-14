import re
from pathlib import Path
from typing import Any, Dict, List

from app.core.logging_config import logger
from app.services.scanner_service import UPLOADS_DIR, validate_project_id


class CodeReviewService:
    def __init__(self) -> None:
        self.uploads_dir = UPLOADS_DIR

    def review_project(self, project_id: str) -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        files = [path for path in project_dir.rglob("*") if path.is_file()]
        findings: List[Dict[str, str]] = []
        recommendations: List[str] = []
        metrics = self._compute_metrics(files)

        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if re.search(r"\b(eval|exec|os\.system|subprocess\.|shell=True)\b", content):
                findings.append({"severity": "high", "title": "Unsafe execution pattern", "details": f"Potential unsafe execution or shell usage detected in {path.relative_to(project_dir)}"})
            if re.search(r"select\s+.*from|insert\s+into|update\s+.*set|delete\s+from", content, re.IGNORECASE):
                findings.append({"severity": "medium", "title": "Potential SQL query construction", "details": f"Query construction found in {path.relative_to(project_dir)}"})
            if re.search(r"innerHTML|document\.write|eval\(|localStorage\.setItem", content):
                findings.append({"severity": "medium", "title": "Potential XSS surface", "details": f"DOM manipulation or dynamic HTML usage detected in {path.relative_to(project_dir)}"})
            if re.search(r"TODO|FIXME|HACK", content):
                findings.append({"severity": "low", "title": "Technical debt marker", "details": f"TODO/FIXME marker detected in {path.relative_to(project_dir)}"})

        if findings:
            recommendations.append("Add automated security scanning and code quality checks to CI.")
        if metrics["functions"] > 40:
            recommendations.append("Consider splitting large modules into smaller, focused services.")
        if metrics["classes"] > 12:
            recommendations.append("Review inheritance and cohesion to improve maintainability.")
        if not recommendations:
            recommendations.append("The codebase looks well structured; keep automated testing and refactoring discipline.")

        return {
            "project_id": project_id,
            "summary": f"Reviewed {len(files)} files and found {len(findings)} review signals across the repository.",
            "findings": findings,
            "recommendations": recommendations,
            "metrics": metrics,
            "status": "success",
        }

    def _compute_metrics(self, files: List[Path]) -> Dict[str, int]:
        classes = 0
        functions = 0
        lines = 0
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            lines += len(content.splitlines())
            classes += len(re.findall(r"\bclass\s+\w+", content))
            functions += len(re.findall(r"\bdef\s+\w+", content))
        return {"files": len(files), "classes": classes, "functions": functions, "lines": lines}
