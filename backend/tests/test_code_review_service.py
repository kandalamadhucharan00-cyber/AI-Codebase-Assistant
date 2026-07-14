import uuid
from app.services.code_review_service import CodeReviewService


def test_review_file_returns_structured_findings(tmp_path):
    project_id = str(uuid.uuid4())
    project_dir = tmp_path / project_id
    project_dir.mkdir(parents=True, exist_ok=True)

    target_file = project_dir / "app.py"
    target_file.write_text(
        "import os\n"
        "def run(user_input):\n"
        "    return eval(user_input)\n",
        encoding="utf-8",
    )

    service = CodeReviewService()
    service.uploads_dir = tmp_path

    response = service.review_file(project_id, "app.py", "Review this file")

    assert response["status"] == "success"
    assert response["file_path"] == "app.py"
    assert response["language"] == "Python"
    assert any("unsafe execution" in item.lower() for item in response["security_vulnerabilities"])
    assert response["refactored_code"]
