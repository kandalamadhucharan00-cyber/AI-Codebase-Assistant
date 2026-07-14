from typing import Any, Dict, List, Optional

from app.core.logging_config import logger
from app.rag.llm_service import LLMService
from app.rag.prompt_builder import build_rag_prompt
from app.rag.retriever import CodebaseRetriever
from app.services.scanner_service import UPLOADS_DIR, validate_project_id
from app.utils.file_reader import detect_language


class TestGenerationService:
    def __init__(self, retriever: Optional[CodebaseRetriever] = None, llm_service: Optional[LLMService] = None) -> None:
        self.uploads_dir = UPLOADS_DIR
        self.retriever = retriever or CodebaseRetriever()
        self.llm_service = llm_service or LLMService()
        self.rag_prompt = build_rag_prompt()

    def generate_tests(self, project_id: str, file_path: str, framework: str = "pytest", prompt: str = "Generate focused tests.") -> Dict[str, Any]:
        validate_project_id(project_id)
        project_dir = self.uploads_dir / project_id
        if not project_dir.exists() or not project_dir.is_dir():
            raise FileNotFoundError("Project not found")

        target_path = project_dir / file_path
        if not target_path.exists() or not target_path.is_file():
            raise FileNotFoundError("Source file not found")

        language = detect_language(target_path)
        question = (
            f"Generate {framework} tests for the selected source file at {file_path}. "
            f"The source language is {language}. Use the project context and the user guidance: {prompt}"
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
        code = self._build_fallback_tests(language, framework, file_path)

        try:
            llm = self.llm_service.llm
            response = (self.rag_prompt | llm).invoke({
                "context": context_text,
                "question": question,
            })
            generated = response.content.strip() if hasattr(response, "content") else str(response)
            if generated and generated.strip():
                code = generated
        except Exception as exc:
            logger.warning("Falling back to local test generation: %s", exc)
            code = self._build_fallback_tests(language, framework, file_path)

        logger.info("Test generation completed.")
        return {
            "status": "success",
            "project_id": project_id,
            "file_path": file_path,
            "language": language,
            "framework": framework,
            "code": code,
            "confidence": confidence,
            "sources": sources,
        }

    def _build_fallback_tests(self, language, framework, file_path) -> str:
        if framework.lower() == "jest":
            return f"describe('{file_path}', () => {{\n  it('renders a basic smoke test', () => {{\n    expect(true).toBe(true);\n  }});\n}});"
        if framework.lower() == "unittest":
            return f"import unittest\n\nclass Test{file_path.replace('.', '').replace('/', '')}(unittest.TestCase):\n    def test_smoke(self):\n        self.assertTrue(True)\n\nif __name__ == '__main__':\n    unittest.main()"
        if framework.lower() == "junit":
            return f"public class {file_path.replace('/', '').replace('.', '')}Test {{\n    @Test\n    public void smokeTest() {{\n        assertTrue(true);\n    }}\n}}"
        return f"def test_{file_path.replace('/', '_').replace('.', '_')}_smoke():\n    assert True"
