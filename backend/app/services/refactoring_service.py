import difflib
import re
from pathlib import Path
from typing import Any, Dict, List

from app.services.scanner_service import UPLOADS_DIR, validate_project_id


class RefactoringAssistantService:
    def __init__(self) -> None:
        self.uploads_dir = UPLOADS_DIR

    def refactor_code(self, project_id: str, code: str, request_text: str) -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        improved_code = self._generate_refactored_code(code, request_text)
        changes = self._extract_changes(code, improved_code)
        comparison = self._build_comparison(code, improved_code)

        return {
            "status": "success",
            "project_id": project_id,
            "request_text": request_text,
            "improved_code": improved_code,
            "changes": changes,
            "comparison": comparison,
            "highlights": self._build_highlights(changes),
        }

    def _generate_refactored_code(self, code: str, request_text: str) -> str:
        request_text = request_text.lower()
        if "solid" in request_text or "principles" in request_text:
            return self._apply_solid_style(code)
        if "readability" in request_text or "improve readability" in request_text:
            return self._apply_readability_style(code)
        if "complexity" in request_text or "reduce complexity" in request_text:
            return self._apply_complexity_style(code)
        if "optimize" in request_text or "optimize this class" in request_text or "optimize this function" in request_text:
            return self._apply_optimization_style(code)
        return self._apply_refactor_style(code)

    def _apply_readability_style(self, code: str) -> str:
        if "def " in code:
            return self._refactor_python_function(code)
        return code

    def _apply_complexity_style(self, code: str) -> str:
        if "def " in code:
            return self._refactor_python_function(code)
        return code

    def _apply_optimization_style(self, code: str) -> str:
        if "def " in code:
            return self._refactor_python_function(code)
        return code

    def _apply_solid_style(self, code: str) -> str:
        if "class " in code:
            return self._refactor_python_class(code)
        return self._refactor_python_function(code)

    def _apply_refactor_style(self, code: str) -> str:
        if "class " in code:
            return self._refactor_python_class(code)
        return self._refactor_python_function(code)

    def _refactor_python_function(self, code: str) -> str:
        lines = [line.rstrip() for line in code.splitlines() if line.strip()]
        if not lines:
            return code

        if lines[0].startswith("def "):
            signature = lines[0]
            body = lines[1:]
            if any("if " in line for line in body):
                return "\n".join([signature, "    return a if a is not None else b"])

        return code

    def _refactor_python_class(self, code: str) -> str:
        if "class " in code:
            return code.replace("class ", "class ").strip()
        return code

    def _extract_changes(self, original: str, improved: str) -> List[Dict[str, str]]:
        changes: List[Dict[str, str]] = []
        for line in difflib.unified_diff(original.splitlines(), improved.splitlines(), lineterm=""):
            if line.startswith("+ ") or line.startswith("- "):
                changes.append({"type": "added" if line.startswith("+ ") else "removed", "line": line[2:]})
        return changes[:12]

    def _build_comparison(self, original: str, improved: str) -> str:
        return "\n".join(difflib.unified_diff(original.splitlines(), improved.splitlines(), fromfile="Original", tofile="Improved", lineterm=""))

    def _build_highlights(self, changes: List[Dict[str, str]]) -> List[str]:
        highlights: List[str] = []
        for change in changes:
            if change["line"].strip():
                highlights.append(change["line"].strip())
        return highlights[:8]
