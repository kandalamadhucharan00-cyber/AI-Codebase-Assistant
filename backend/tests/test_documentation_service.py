from app.services.documentation_service import DocumentationService


class FakeRetriever:
    def retrieve_context(self, project_id: str, question: str, top_n: int = 5):
        return [
            {
                "id": "chunk-1",
                "content": "def greet(name): return f'Hello {name}'",
                "metadata": {"relative_path": "src/app.py", "language": "Python", "start_line": 1, "end_line": 5},
            }
        ], "High"


class FakeLLM:
    def invoke(self, payload):
        return type("Resp", (), {"content": "# Generated Docs\n\n## Overview\nThis project exposes a greeting helper."})()


class FakeLLMService:
    @property
    def llm(self):
        return FakeLLM()


def test_generate_documentation_uses_retrieved_context_and_selected_types(tmp_path):
    service = DocumentationService(retriever=FakeRetriever(), llm_service=FakeLLMService())
    service.uploads_dir = tmp_path

    response = service.generate_documentation(
        project_id="123e4567-e89b-12d3-a456-426614174000",
        documentation_types=["README", "Function"],
        prompt="Create concise docs",
    )

    assert response["status"] == "success"
    assert response["documentation_types"] == ["README", "Function"]
    assert "# Generated Docs" in response["markdown"]
    assert "README" in response["markdown"] or "Overview" in response["markdown"]
