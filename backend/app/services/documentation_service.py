from typing import Any, Dict, List, Optional

from app.core.logging_config import logger
from app.rag.llm_service import LLMService
from app.rag.prompt_builder import build_rag_prompt
from app.rag.retriever import CodebaseRetriever
from app.services.scanner_service import UPLOADS_DIR, validate_project_id


class DocumentationService:
    def __init__(self, retriever: Optional[CodebaseRetriever] = None, llm_service: Optional[LLMService] = None) -> None:
        self.uploads_dir = UPLOADS_DIR
        self.retriever = retriever or CodebaseRetriever()
        self.llm_service = llm_service or LLMService()
        self.rag_prompt = build_rag_prompt()

    def generate_documentation(
        self,
        project_id: str,
        documentation_types: Optional[List[str]] = None,
        prompt: str = "Generate concise, developer-friendly documentation.",
    ) -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        selected_types = documentation_types or ["README"]
        question = (
            f"Generate documentation for the following requested outputs: {', '.join(selected_types)}. "
            f"Use the project context and the user's guidance: {prompt}"
        )

        retrieved_chunks, confidence = self.retriever.retrieve_context(project_id=project_id, question=question, top_n=8)

        context_parts: List[str] = []
        sources: List[Dict[str, Any]] = []
        for chunk in retrieved_chunks:
            metadata = chunk.get("metadata", {})
            rel_path = metadata.get("relative_path", "unknown")
            content = chunk.get("content", "")
            context_parts.append(f"--- File: {rel_path} ---\n{content}")
            sources.append({
                "file": rel_path,
                "language": metadata.get("language", "Unknown"),
                "start_line": metadata.get("start_line", 1),
                "end_line": metadata.get("end_line", 1),
            })

        context_text = "\n\n".join(context_parts) if context_parts else "No project context was found."
        markdown = self._build_fallback_markdown(project_dir, selected_types, prompt, context_text)

        try:
            llm = self.llm_service.llm
            response = (self.rag_prompt | llm).invoke({
                "context": context_text,
                "question": question,
            })
            generated = response.content.strip() if hasattr(response, "content") else str(response)
            if generated and generated.strip():
                markdown = generated if generated.startswith("#") else f"# Generated Documentation\n\n{generated}"
        except Exception as exc:
            logger.warning("Falling back to local documentation generation: %s", exc)
            markdown = self._build_fallback_markdown(project_dir, selected_types, prompt, context_text)

        logger.info("Documentation generation completed.")
        return {
            "status": "success",
            "project_id": project_id,
            "documentation_types": selected_types,
            "markdown": markdown,
            "confidence": confidence,
            "sources": sources,
        }

    def _build_fallback_markdown(self, project_dir, selected_types, prompt, context_text) -> str:
        files = sorted([path.name for path in project_dir.rglob("*") if path.is_file()])[:10]
        summary = f"# Documentation for {project_dir.name}\n\n"
        summary += f"This documentation was generated from the repository contents and the request: {prompt}.\n\n"
        summary += "## Included sections\n"
        for item in selected_types:
            summary += f"- {item}\n"
        summary += "\n## Repository highlights\n"
        if files:
            for filename in files:
                summary += f"- {filename}\n"
        else:
            summary += "- No project files were discovered.\n"
        summary += "\n## Notes\n"
        summary += "The project was analyzed locally so the documentation is available even when the remote AI model is unavailable."
        return summary
