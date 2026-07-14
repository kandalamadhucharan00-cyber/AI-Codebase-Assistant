import re
from pathlib import Path
from typing import Any, Dict, List

from app.services.scanner_service import UPLOADS_DIR, validate_project_id
from app.utils.file_filter import SUPPORTED_EXTENSIONS


class RepositorySummaryService:
    def __init__(self, retriever: Any | None = None, llm_service: Any | None = None) -> None:
        self.uploads_dir = UPLOADS_DIR
        self.retriever = retriever
        self.llm_service = llm_service

    def generate_summary(self, project_id: str) -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        files = [path for path in project_dir.rglob("*") if path.is_file()]
        frameworks = self._detect_frameworks(files)
        languages = self._detect_languages(files)
        folders = self._collect_folders(project_dir)
        entry_points = self._collect_entry_points(files)
        api_endpoints = self._detect_api_endpoints(files)
        database = self._detect_database(files)
        authentication = self._detect_authentication(files)
        classes = self._detect_classes(files)
        functions = self._detect_functions(files)
        architecture = self._summarize_architecture(project_dir, frameworks, files)
        project_purpose = self._infer_project_purpose(project_dir, files)

        markdown = self._build_markdown(
            project_name=project_dir.name,
            project_purpose=project_purpose,
            folders=folders,
            frameworks=frameworks,
            languages=languages,
            database=database,
            authentication=authentication,
            api_endpoints=api_endpoints,
            classes=classes,
            functions=functions,
            architecture=architecture,
        )

        return {
            "status": "success",
            "project_id": project_id,
            "project_name": project_dir.name,
            "project_purpose": project_purpose,
            "folder_structure": folders,
            "technologies": frameworks,
            "frameworks": frameworks,
            "database": database,
            "authentication": authentication,
            "api_endpoints": api_endpoints,
            "main_classes": classes,
            "main_functions": functions,
            "overall_architecture": architecture,
            "markdown": markdown,
        }

    def _detect_frameworks(self, files: List[Path]) -> List[str]:
        framework_markers = {
            "FastAPI": ["fastapi", "APIRouter"],
            "React": ["react", "from 'react'", 'from "react"'],
            "Express": ["express"],
            "Django": ["django"],
            "Flask": ["flask"],
            "Vite": ["vite"],
            "Tailwind CSS": ["tailwindcss"],
            "PyTorch": ["torch"],
            "TensorFlow": ["tensorflow"],
            "LangChain": ["langchain"],
            "ChromaDB": ["chromadb"],
            "Gemini": ["gemini"],
            "OpenAI": ["openai"],
            "PostgreSQL": ["postgresql", "psycopg"],
            "MongoDB": ["mongodb", "pymongo"],
            "SQLite": ["sqlite3"],
        }
        detected: List[str] = []
        for path in files:
            if path.suffix.lower() not in SUPPORTED_EXTENSIONS and path.name not in {"Dockerfile", ".env.example"}:
                continue
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for framework, markers in framework_markers.items():
                if any(marker in content.lower() for marker in markers) and framework not in detected:
                    detected.append(framework)
        return detected

    def _detect_languages(self, files: List[Path]) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for path in files:
            lang = self._language_for_path(path)
            if lang:
                counts[lang] = counts.get(lang, 0) + 1
        return dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

    def _language_for_path(self, path: Path) -> str | None:
        mapping = {
            ".py": "Python",
            ".js": "JavaScript",
            ".ts": "TypeScript",
            ".tsx": "TypeScript",
            ".jsx": "JavaScript",
            ".java": "Java",
            ".go": "Go",
            ".rs": "Rust",
            ".php": "PHP",
            ".cs": "C#",
            ".sql": "SQL",
            ".html": "HTML",
            ".css": "CSS",
            ".json": "JSON",
            ".md": "Markdown",
            ".yaml": "YAML",
            ".yml": "YAML",
        }
        return mapping.get(path.suffix.lower())

    def _collect_folders(self, project_dir: Path) -> List[str]:
        return [path.relative_to(project_dir).as_posix() for path in sorted(project_dir.rglob("*")) if path.is_dir() and path != project_dir]

    def _collect_entry_points(self, files: List[Path]) -> List[str]:
        names = {"main.py", "app.py", "index.js", "server.js", "manage.py", "main.ts", "main.tsx", "package.json"}
        return [path.name for path in files if path.name in names]

    def _detect_api_endpoints(self, files: List[Path]) -> List[Dict[str, Any]]:
        endpoints: List[Dict[str, Any]] = []
        patterns = [
            r"@router\.(get|post|put|delete|patch)\(\s*['\"]([^'\"]+)['\"]",
            r"app\.(get|post|put|delete|patch)\(\s*['\"]([^'\"]+)['\"]",
            r"router\.(get|post|put|delete|patch)\(\s*['\"]([^'\"]+)['\"]",
        ]
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for pattern in patterns:
                for match in re.finditer(pattern, content, re.IGNORECASE):
                    endpoints.append({"method": match.group(1).upper(), "path": match.group(2), "file": str(path)})
        return endpoints

    def _detect_database(self, files: List[Path]) -> List[str]:
        database_keywords = ["database", "db", "sqlite", "postgres", "mongo", "redis", "schema"]
        return [path.name for path in files if any(keyword in path.name.lower() for keyword in database_keywords)]

    def _detect_authentication(self, files: List[Path]) -> List[str]:
        auth_patterns = ["auth", "login", "jwt", "oauth", "session", "passport", "security"]
        return [path.as_posix() for path in files if any(token in path.as_posix().lower() for token in auth_patterns)]

    def _detect_classes(self, files: List[Path]) -> List[str]:
        classes: List[str] = []
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for match in re.finditer(r"\bclass\s+(\w+)", content):
                classes.append(match.group(1))
        return classes[:20]

    def _detect_functions(self, files: List[Path]) -> List[str]:
        functions: List[str] = []
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for match in re.finditer(r"\bdef\s+(\w+)", content):
                functions.append(match.group(1))
        return functions[:20]

    def _infer_project_purpose(self, project_dir: Path, files: List[Path]) -> str:
        readme = next((path for path in files if path.name.lower() == "readme.md"), None)
        if readme and readme.exists():
            try:
                text = readme.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                return f"{project_dir.name} appears to be a software project with {len(files)} files."
            if len(text.strip()) > 20:
                return text.splitlines()[0].strip().lstrip("# ") or f"{project_dir.name} appears to be a software project with {len(files)} files."
        return f"{project_dir.name} appears to be a software project with {len(files)} files."

    def _summarize_architecture(self, project_dir: Path, frameworks: List[str], files: List[Path]) -> str:
        entry_points = self._collect_entry_points(files)
        return (
            f"The project is organized around {', '.join(entry_points) or 'entry-point files'} and uses "
            f"{', '.join(frameworks) or 'a lightweight stack'} to coordinate the application layers."
        )

    def _build_markdown(self, project_name: str, project_purpose: str, folders: List[str], frameworks: List[str], languages: Dict[str, int], database: List[str], authentication: List[str], api_endpoints: List[Dict[str, Any]], classes: List[str], functions: List[str], architecture: str) -> str:
        sections = [
            f"# Repository Summary: {project_name}",
            "",
            "## Project Purpose",
            project_purpose,
            "",
            "## Folder Structure",
            *[f"- {folder}" for folder in folders[:20]],
            "",
            "## Technologies Used",
            *[f"- {framework}" for framework in frameworks],
            "",
            "## Frameworks",
            *[f"- {framework}" for framework in frameworks],
            "",
            "## Database",
            *([f"- {item}" for item in database] if database else ["- None detected"]),
            "",
            "## Authentication",
            *([f"- {item}" for item in authentication] if authentication else ["- None detected"]),
            "",
            "## API Endpoints",
            *([f"- {endpoint['method']} {endpoint['path']}" for endpoint in api_endpoints[:20]] if api_endpoints else ["- None detected"]),
            "",
            "## Main Classes",
            *([f"- {item}" for item in classes] if classes else ["- None detected"]),
            "",
            "## Main Functions",
            *([f"- {item}" for item in functions] if functions else ["- None detected"]),
            "",
            "## Overall Architecture",
            architecture,
            "",
            "## Notes",
            "Generated automatically from the scanned repository contents.",
        ]
        return "\n".join(sections)
