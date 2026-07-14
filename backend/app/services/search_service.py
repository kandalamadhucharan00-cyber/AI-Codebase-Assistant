import re
from pathlib import Path
from typing import Any, Dict, List

from app.core.logging_config import logger
from app.rag.embedding_service import EmbeddingService
from app.rag.vector_store import VectorStore
from app.services.scanner_service import UPLOADS_DIR, validate_project_id


class UniversalSearchService:
    def __init__(self) -> None:
        self.uploads_dir = UPLOADS_DIR
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def search(self, project_id: str, query: str, search_types: List[str] | None = None) -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        search_types = search_types or ["files", "functions", "classes", "variables", "comments", "markdown", "configuration"]
        query_embedding = self.embedding_service.generate_query_embedding(query)
        raw_results = self.vector_store.similarity_search(project_id=project_id, query_embedding=query_embedding, top_n=20)

        if not raw_results:
            raw_results = self._fallback_search(project_dir, query)

        filtered_results: List[Dict[str, Any]] = []
        for result in raw_results:
            metadata = result.get("metadata", {})
            search_type = metadata.get("search_type") or self._infer_search_type(metadata.get("file_name", ""), result.get("content", ""))
            if search_type not in search_types:
                continue
            snippet = self._build_snippet(result.get("content", ""))
            filtered_results.append(
                {
                    "id": result.get("id", ""),
                    "file_path": metadata.get("relative_path", metadata.get("file_name", "unknown")),
                    "snippet": snippet,
                    "score": round(float(result.get("distance", 1.0)), 4),
                    "search_type": search_type,
                    "start_line": int(metadata.get("start_line", 1)),
                    "end_line": int(metadata.get("end_line", 1)),
                }
            )

        counts = {search_type: 0 for search_type in search_types}
        for item in filtered_results:
            counts[item["search_type"]] = counts.get(item["search_type"], 0) + 1

        return {
            "status": "success",
            "project_id": project_id,
            "query": query,
            "results": filtered_results,
            "counts": counts,
        }

    def _fallback_search(self, project_dir: Path, query: str) -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []
        for path in project_dir.rglob('*'):
            if not path.is_file():
                continue
            try:
                content = path.read_text(encoding='utf-8', errors='ignore')
            except Exception:
                continue
            if query.lower() in content.lower():
                snippet = self._build_snippet(content)
                results.append(
                    {
                        'id': str(path.relative_to(project_dir)),
                        'distance': 0.0,
                        'content': snippet,
                        'metadata': {'relative_path': str(path.relative_to(project_dir)), 'file_name': path.name, 'start_line': 1, 'end_line': 1},
                    }
                )
        return results

    def _build_snippet(self, content: str) -> str:
        cleaned = re.sub(r"\s+", " ", content.strip())
        return cleaned[:280] + ("..." if len(cleaned) > 280 else "")

    def _infer_search_type(self, file_name: str, content: str) -> str:
        lower_name = file_name.lower()
        if lower_name.endswith((".md", ".markdown")):
            return "markdown"
        if any(token in lower_name for token in ["config", "settings", "env", "package.json", "requirements", "pyproject", "tsconfig", "vite"]):
            return "configuration"
        if re.search(r"^\s*#", content):
            return "comments"
        if re.search(r"\b(def|class|async def)\b", content):
            return "functions"
        if re.search(r"\bclass\b", content):
            return "classes"
        if re.search(r"\b[A-Za-z_][A-Za-z0-9_]*\s*=", content):
            return "variables"
        return "files"
