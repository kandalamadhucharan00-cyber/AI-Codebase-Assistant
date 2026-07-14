import os
import re
from pathlib import Path
from typing import Any, Dict, List

from collections import Counter

from app.core.logging_config import logger
from app.services.scanner_service import UPLOADS_DIR, validate_project_id
from app.utils.file_filter import SUPPORTED_EXTENSIONS


class ArchitectureService:
    def __init__(self) -> None:
        self.uploads_dir = UPLOADS_DIR

    def analyze_project(self, project_id: str) -> Dict[str, Any]:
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
        database_files = [str(path.relative_to(project_dir)) for path in files if self._looks_like_database(path)]
        authentication = self._detect_authentication(files)
        configuration_files = [str(path.relative_to(project_dir)) for path in files if self._looks_like_config(path)]
        largest_files = self._largest_files(files, project_dir)
        dependency_graph = self._dependency_graph(files, project_dir)
        import_graph = self._import_graph(files, project_dir)
        module_graph = self._module_graph(files, project_dir)
        call_graph = self._call_graph(files, project_dir)
        api_graph = self._api_graph(api_endpoints)
        metrics = self._compute_metrics(files)
        statistics = self._build_statistics(project_dir, files, folders, entry_points, api_endpoints, metrics)
        folder_tree = self._build_folder_tree(project_dir)
        summary = self._build_summary(project_name=project_dir.name, frameworks=frameworks, languages=languages, api_endpoints=api_endpoints)
        mermaid = self._build_mermaid(frameworks, api_endpoints)
        graphs = {
            "folder_tree": self._build_mermaid_folder_tree(project_dir),
            "dependency_graph": self._build_mermaid_graph("Dependency Graph", dependency_graph),
            "import_graph": self._build_mermaid_graph("Import Graph", import_graph),
            "module_graph": self._build_mermaid_graph("Module Graph", module_graph),
            "call_graph": self._build_mermaid_graph("Call Graph", call_graph),
            "api_graph": self._build_mermaid_graph("API Graph", api_graph),
        }

        return {
            "status": "success",
            "project_name": project_dir.name,
            "frameworks": frameworks,
            "languages": languages,
            "folders": folders,
            "entry_points": entry_points,
            "api_endpoints": api_endpoints,
            "database_files": database_files,
            "authentication": authentication,
            "configuration_files": configuration_files,
            "largest_files": largest_files,
            "architecture_summary": summary,
            "dependency_graph": dependency_graph,
            "import_graph": import_graph,
            "module_graph": module_graph,
            "call_graph": call_graph,
            "api_graph": api_graph,
            "graphs": graphs,
            "mermaid_diagram": mermaid,
            "code_metrics": metrics,
            "statistics": statistics,
            "folder_tree": folder_tree,
        }

    def _detect_frameworks(self, files: List[Path]) -> List[str]:
        framework_markers = {
            "FastAPI": ["fastapi", "from fastapi", "APIRouter"],
            "React": ["react", "from 'react'", "from \"react\""],
            "Next.js": ["next/router", "next/head"],
            "Express": ["express", "require('express')"],
            "Django": ["django"],
            "Flask": ["flask"],
            "Spring": ["springframework"],
            "Vue": ["vue"],
            "Angular": ["@angular"],
            "TensorFlow": ["tensorflow"],
            "PyTorch": ["torch"],
            "LangChain": ["langchain"],
            "LlamaIndex": ["llama_index"],
            "ChromaDB": ["chromadb"],
            "FAISS": ["faiss"],
            "OpenAI": ["openai"],
            "Gemini": ["gemini"],
            "HuggingFace": ["transformers", "huggingface"],
            "Docker": ["dockerfile"],
            "Kubernetes": ["k8s", "helm"],
            "PostgreSQL": ["postgresql", "psycopg"],
            "MongoDB": ["pymongo", "mongodb"],
            "Redis": ["redis"],
        }
        detected: List[str] = []
        for file_path in files:
            if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS and file_path.name not in {"Dockerfile", ".env.example"}:
                continue
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for framework, markers in framework_markers.items():
                if any(marker in content.lower() for marker in markers):
                    if framework not in detected:
                        detected.append(framework)
        return detected

    def _detect_languages(self, files: List[Path]) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for file_path in files:
            lang = self._language_for_path(file_path)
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
            ".rb": "Ruby",
            ".cs": "C#",
            ".cpp": "C++",
            ".c": "C",
            ".sql": "SQL",
            ".html": "HTML",
            ".css": "CSS",
            ".json": "JSON",
            ".yaml": "YAML",
            ".yml": "YAML",
            ".md": "Markdown",
            ".txt": "Text",
        }
        return mapping.get(path.suffix.lower())

    def _collect_folders(self, project_dir: Path) -> List[str]:
        folders = []
        for path in sorted(project_dir.rglob("*")):
            if path.is_dir() and path != project_dir:
                folders.append(path.relative_to(project_dir).as_posix())
        return folders

    def _collect_entry_points(self, files: List[Path]) -> List[str]:
        names = {"main.py", "app.py", "index.js", "server.js", "manage.py", "main.ts", "main.tsx", "package.json", "Dockerfile"}
        return [path.name for path in files if path.name in names]

    def _detect_api_endpoints(self, files: List[Path]) -> List[Dict[str, Any]]:
        endpoints: List[Dict[str, Any]] = []
        patterns = [
            r"@router\.(get|post|put|delete|patch)\(\s*['\"]([^'\"]+)['\"]",
            r"@bp\.(get|post|put|delete|patch)\(\s*['\"]([^'\"]+)['\"]",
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
                    method = match.group(1).upper()
                    endpoint = match.group(2)
                    endpoints.append({"method": method, "path": endpoint, "file": str(path)})
        return endpoints

    def _looks_like_database(self, path: Path) -> bool:
        name = path.name.lower()
        return any(token in name for token in ["database", "db", "sqlite", "schema", "model"])

    def _detect_authentication(self, files: List[Path]) -> List[str]:
        auth_patterns = ["auth", "login", "jwt", "oauth", "session", "passport", "security"]
        matches: List[str] = []
        for path in files:
            if any(token in path.as_posix().lower() for token in auth_patterns):
                matches.append(path.as_posix())
        return matches

    def _looks_like_config(self, path: Path) -> bool:
        name = path.name.lower()
        return name in {"settings.py", "config.py", "requirements.txt", "package.json", "pyproject.toml", "dockerfile", ".env", ".env.example", "tsconfig.json", "vite.config.ts"}

    def _largest_files(self, files: List[Path], project_dir: Path) -> List[Dict[str, Any]]:
        ranked = sorted(files, key=lambda item: item.stat().st_size if item.exists() else 0, reverse=True)[:10]
        return [{"file": str(path.relative_to(project_dir)), "size": path.stat().st_size} for path in ranked if path.exists()]

    def _dependency_graph(self, files: List[Path], project_dir: Path) -> List[Dict[str, str]]:
        graph: List[Dict[str, str]] = []
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for match in re.finditer(r"from\s+([\w\.]+)\s+import|import\s+([\w\.]+)", content):
                module = match.group(1) or match.group(2)
                if module and module.startswith("."):
                    continue
                graph.append({"source": str(path.relative_to(project_dir)), "target": module})
        return graph

    def _import_graph(self, files: List[Path], project_dir: Path) -> List[Dict[str, str]]:
        graph: List[Dict[str, str]] = []
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for match in re.finditer(r"from\s+([\w\.]+)\s+import|import\s+([\w\.]+)", content):
                module = match.group(1) or match.group(2)
                if module and module.startswith("."):
                    continue
                graph.append({"source": self._module_name(path, project_dir), "target": module})
        return graph

    def _module_graph(self, files: List[Path], project_dir: Path) -> List[Dict[str, str]]:
        graph: List[Dict[str, str]] = []
        for path in files:
            rel_path = str(path.relative_to(project_dir))
            if path.parent != project_dir and path.parent != project_dir.parent:
                graph.append({"source": str(path.parent.relative_to(project_dir)), "target": rel_path})
        return graph

    def _call_graph(self, files: List[Path], project_dir: Path) -> List[Dict[str, str]]:
        graph: List[Dict[str, str]] = []
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for match in re.finditer(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*\(", content):
                name = match.group(1)
                if name in {"if", "for", "while", "print", "return"}:
                    continue
                graph.append({"source": self._module_name(path, project_dir), "target": name})
        return graph

    def _api_graph(self, api_endpoints: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        return [{"source": endpoint["method"], "target": endpoint["path"]} for endpoint in api_endpoints]

    def _module_name(self, path: Path, project_dir: Path) -> str:
        return str(path.relative_to(project_dir)).replace("\\", "/")

    def _build_statistics(self, project_dir: Path, files: List[Path], folders: List[str], entry_points: List[str], api_endpoints: List[Dict[str, Any]], metrics: Dict[str, int]) -> Dict[str, Any]:
        return {
            "project_name": project_dir.name,
            "folder_count": len(folders),
            "file_count": len(files),
            "entry_point_count": len(entry_points),
            "endpoint_count": len(api_endpoints),
            "class_count": metrics.get("classes", 0),
            "function_count": metrics.get("functions", 0),
            "language_breakdown": dict(Counter(self._language_for_path(path) for path in files if self._language_for_path(path))),
        }

    def _build_mermaid_folder_tree(self, project_dir: Path) -> str:
        lines = ["graph TD", f"root[{project_dir.name}]" ]
        for path in sorted(project_dir.rglob("*")):
            if path.is_dir() and path != project_dir:
                rel = path.relative_to(project_dir).as_posix().replace("/", " --> ")
                lines.append(f"{path.parent.name} --> {path.name}")
        return "\n".join(lines)

    def _build_mermaid_graph(self, title: str, graph_edges: List[Dict[str, str]]) -> str:
        lines = ["graph TD"]
        seen: set[str] = set()
        for edge in graph_edges[:30]:
            source = edge["source"].replace("/", "_").replace(".", "_").replace("-", "_")
            target = edge["target"].replace("/", "_").replace(".", "_").replace("-", "_")
            safe_source = re.sub(r"[^A-Za-z0-9_]", "_", source)
            safe_target = re.sub(r"[^A-Za-z0-9_]", "_", target)
            if safe_source and safe_target:
                lines.append(f"{safe_source} --> {safe_target}")
                seen.add(safe_source)
                seen.add(safe_target)
        if not lines[1:]:
            lines.append(f"{title.replace(' ', '_')}[No relationships detected]")
        return "\n".join(lines)

    def _compute_metrics(self, files: List[Path]) -> Dict[str, int]:
        classes = 0
        interfaces = 0
        enums = 0
        functions = 0
        methods = 0
        for path in files:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            classes += len(re.findall(r"\bclass\s+\w+", content))
            interfaces += len(re.findall(r"\binterface\s+\w+", content))
            enums += len(re.findall(r"\benum\s+\w+", content))
            functions += len(re.findall(r"\bdef\s+\w+", content))
            methods += len(re.findall(r"\bdef\s+\w+", content))
        return {"classes": classes, "interfaces": interfaces, "enums": enums, "functions": functions, "methods": methods}

    def _build_folder_tree(self, project_dir: Path) -> str:
        lines = [project_dir.name + "/"]
        for path in sorted(project_dir.rglob("*")):
            if path.is_dir() and path != project_dir:
                rel = path.relative_to(project_dir).as_posix()
                lines.append("  " + rel.replace("/", "/\n  "))
        return "\n".join(lines)

    def _build_summary(self, project_name: str, frameworks: List[str], languages: Dict[str, int], api_endpoints: List[Dict[str, Any]]) -> str:
        return (
            f"{project_name} is structured as a multi-layered application with {', '.join(frameworks) or 'generic components'} "
            f"and a language mix of {', '.join(languages.keys())}. "
            f"The project exposes {len(api_endpoints)} API endpoints and is prepared for further AI-assisted navigation."
        )

    def _build_mermaid(self, frameworks: List[str], api_endpoints: List[Dict[str, Any]]) -> str:
        base = ["graph TD"]
        if any(frame in frameworks for frame in ["FastAPI", "Flask", "Django", "Express", "Spring"]):
            base.append("Frontend --> API")
            base.append("API --> Services")
            base.append("Services --> Data")
        if "LangChain" in frameworks or "LlamaIndex" in frameworks:
            base.append("API --> AI")
        if "ChromaDB" in frameworks or "FAISS" in frameworks:
            base.append("AI --> VectorDB")
        if "Gemini" in frameworks or "OpenAI" in frameworks:
            base.append("AI --> LLM")
        return "\n".join(base)
