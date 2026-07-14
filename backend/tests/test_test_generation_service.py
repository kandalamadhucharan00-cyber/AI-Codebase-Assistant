import uuid

from app.services.test_generation_service import TestGenerationService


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
        return type("Resp", (), {"content": "def test_greet():\n    assert True"})()


class FakeLLMService:
    @property
    def llm(self):
        return FakeLLM()


def test_generate_tests_uses_selected_file_and_framework(tmp_path):
    project_id = str(uuid.uuid4())
    project_dir = tmp_path / project_id
    project_dir.mkdir(parents=True, exist_ok=True)

    target_file = project_dir / "app.py"
    target_file.write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")

    service = TestGenerationService(retriever=FakeRetriever(), llm_service=FakeLLMService())
    service.uploads_dir = tmp_path

    response = service.generate_tests(project_id, "app.py", framework="pytest")

    assert response["status"] == "success"
    assert response["framework"] == "pytest"
    assert response["language"] == "Python"
    assert "test_greet" in response["code"]
