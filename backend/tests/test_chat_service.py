from app.services.chat_service import ChatService


class FakeMemory:
    def get_history_string(self, project_id: str) -> str:
        return ""

    def add_turn(self, project_id: str, question: str, answer: str) -> None:
        return None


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
        raise RuntimeError("simulated llm failure")


class FakeLLMService:
    @property
    def llm(self):
        return FakeLLM()


class FakePrompt:
    def __or__(self, other):
        return self

    def invoke(self, payload):
        return type("Resp", (), {"content": ""})()


def test_answer_question_returns_fallback_when_llm_fails(monkeypatch):
    service = ChatService()
    service.memory = FakeMemory()
    service.retriever = FakeRetriever()
    service.condense_prompt = FakePrompt()
    service.rag_prompt = FakePrompt()
    service.llm_service = FakeLLMService()
    service.llm = None

    monkeypatch.setattr("app.services.chat_service.verify_project_exists", lambda project_id: None)

    response = service.answer_question(
        project_id="123e4567-e89b-12d3-a456-426614174000",
        question="What does this function do?",
    )

    assert response.status == "success"
    assert "Relevant context" in response.answer or "I couldn't find" in response.answer
    assert response.retrieved_chunks == 1
