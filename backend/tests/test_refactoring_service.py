from pathlib import Path

from app.services.refactoring_service import RefactoringAssistantService


def test_refactor_code_returns_improved_code_and_changes(tmp_path):
    service = RefactoringAssistantService()
    project_dir = tmp_path / "demo-project"
    project_dir.mkdir(parents=True)
    service.uploads_dir = tmp_path

    response = service.refactor_code(
        project_id="demo-project",
        code="def add(a, b):\n    if a is None:\n        return b\n    if b is None:\n        return a\n    return a + b\n",
        request_text="Improve readability and reduce complexity",
    )

    assert response["status"] == "success"
    assert response["improved_code"]
    assert response["changes"]
    assert response["comparison"]
