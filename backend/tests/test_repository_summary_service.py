from pathlib import Path

from app.services.repository_summary_service import RepositorySummaryService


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
        return type("Resp", (), {"content": "# Repository Summary\n\n## Project Purpose\nThis project helps users manage greetings."})()


class FakeLLMService:
    @property
    def llm(self):
        return FakeLLM()


def test_generate_repository_summary_builds_markdown(tmp_path):
    service = RepositorySummaryService(retriever=FakeRetriever(), llm_service=FakeLLMService())
    project_dir = tmp_path / "demo-project"
    project_dir.mkdir(parents=True)
    (project_dir / "app.py").write_text("def greet(name):\n    return f'Hello {name}'\n", encoding="utf-8")
    (project_dir / "README.md").write_text("# Demo\n", encoding="utf-8")
    service.uploads_dir = tmp_path

    response = service.generate_summary(project_id="demo-project")

    assert response["status"] == "success"
    assert response["project_name"] == "demo-project"
    assert "# Repository Summary" in response["markdown"]
    assert response["project_purpose"]
