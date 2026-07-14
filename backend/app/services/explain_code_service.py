import re
from pathlib import Path
from typing import Any, Dict, List

from app.services.scanner_service import UPLOADS_DIR, validate_project_id


class ExplainCodeService:
    def __init__(self) -> None:
        self.uploads_dir = UPLOADS_DIR

    def explain_code(self, project_id: str, function_name: str, code: str) -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        explanation = self._build_explanation(function_name=function_name, code=code)
        dependencies = self._detect_dependencies(code)
        return {
            "status": "success",
            "project_id": project_id,
            "function_name": function_name,
            "code": code,
            "explanation": explanation,
            "dependencies": dependencies,
        }

    def _build_explanation(self, function_name: str, code: str) -> Dict[str, str]:
        lines = [line.strip() for line in code.splitlines() if line.strip()]
        purpose = f"{function_name} encapsulates the logic for the provided code snippet."
        inputs = self._extract_inputs(code)
        outputs = self._extract_outputs(code)
        algorithm = self._infer_algorithm(lines)
        time_complexity = self._infer_time_complexity(lines)
        space_complexity = self._infer_space_complexity(lines)
        possible_improvements = self._infer_improvements(lines)

        return {
            "purpose": purpose,
            "inputs": inputs,
            "outputs": outputs,
            "algorithm": algorithm,
            "time_complexity": time_complexity,
            "space_complexity": space_complexity,
            "possible_improvements": possible_improvements,
        }

    def _extract_inputs(self, code: str) -> str:
        match = re.search(r"def\s+(\w+)\((.*?)\):", code)
        if match:
            params = [param.strip() for param in match.group(2).split(',') if param.strip()]
            return ", ".join(params) or "None"
        return "None"

    def _extract_outputs(self, code: str) -> str:
        if "return" in code:
            return "Returns one or more values based on the control flow in the function."
        return "No direct output."

    def _infer_algorithm(self, lines: List[str]) -> str:
        if any("if" in line for line in lines):
            return "The function evaluates conditions and branches accordingly before producing a result."
        return "The function executes a straightforward sequence of statements."

    def _infer_time_complexity(self, lines: List[str]) -> str:
        if any("for " in line for line in lines) or any("while " in line for line in lines):
            return "O(n) in the common case, depending on loop structure."
        return "O(1) for the current implementation."

    def _infer_space_complexity(self, lines: List[str]) -> str:
        if any("for " in line for line in lines) or any("while " in line for line in lines):
            return "O(n) if the implementation stores additional values per iteration."
        return "O(1) for the current implementation."

    def _infer_improvements(self, lines: List[str]) -> str:
        suggestions = []
        if any("if" in line for line in lines):
            suggestions.append("Consider simplifying branching with early returns or guard clauses.")
        if any("return" in line for line in lines):
            suggestions.append("Consider extracting helper logic to reduce duplication.")
        return suggestions or ["The implementation is already concise and readable."]

    def _detect_dependencies(self, code: str) -> List[str]:
        deps = re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", code)
        return [dep for dep in deps if dep not in {"def", "if", "return", "for", "while", "not", "and", "or", "else", "None", "True", "False"}][:10]
