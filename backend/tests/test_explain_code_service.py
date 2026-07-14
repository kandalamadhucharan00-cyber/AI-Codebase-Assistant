from pathlib import Path

from app.services.explain_code_service import ExplainCodeService


def test_explain_code_returns_structured_explanation(tmp_path):
    service = ExplainCodeService()
    project_dir = tmp_path / "demo-project"
    project_dir.mkdir(parents=True)
    (project_dir / "app.py").write_text(
        "def greet(name):\n    if not name:\n        return 'Hello'\n    return f'Hello {name}'\n",
        encoding="utf-8",
    )
    service.uploads_dir = tmp_path

    response = service.explain_code(
        project_id="demo-project",
        function_name="greet",
        code="def greet(name):\n    if not name:\n        return 'Hello'\n    return f'Hello {name}'\n",
    )

    assert response["status"] == "success"
    assert response["explanation"]["purpose"]
    assert response["explanation"]["inputs"]
    assert response["explanation"]["outputs"]
    assert response["explanation"]["algorithm"]
