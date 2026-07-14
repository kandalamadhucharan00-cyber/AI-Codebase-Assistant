from pathlib import Path
from unittest.mock import patch

from app.services.architecture_service import ArchitectureService


def test_analyze_project_generates_graphs_and_statistics(tmp_path):
    project_dir = tmp_path / "demo-project"
    project_dir.mkdir(parents=True)
    (project_dir / "main.py").write_text(
        "from app.api import health\n\ndef greet(name):\n    return name\n",
        encoding="utf-8",
    )
    (project_dir / "app").mkdir()
    (project_dir / "app" / "__init__.py").write_text("", encoding="utf-8")
    (project_dir / "app" / "api").mkdir()
    (project_dir / "app" / "api" / "health.py").write_text(
        "def health():\n    return 'ok'\n",
        encoding="utf-8",
    )

    with patch("app.services.architecture_service.UPLOADS_DIR", tmp_path):
        service = ArchitectureService()
        response = service.analyze_project("demo-project")

    assert response["status"] == "success"
    assert response["statistics"]["folder_count"] >= 2
    assert response["statistics"]["file_count"] >= 2
    assert response["statistics"]["endpoint_count"] == 0
    assert "folder_tree" in response["graphs"]
    assert "dependency_graph" in response["graphs"]
    assert "import_graph" in response["graphs"]
    assert "module_graph" in response["graphs"]
    assert "call_graph" in response["graphs"]
    assert "api_graph" in response["graphs"]
