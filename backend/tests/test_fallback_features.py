from pathlib import Path

from app.services.documentation_service import DocumentationService
from app.services.security_scan_service import SecurityScanService
from app.services.test_generation_service import TestGenerationService


def test_documentation_service_returns_fallback_markdown(tmp_path, monkeypatch):
    project_dir = tmp_path / "demo"
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "README.md").write_text("# Demo Project\n\nA small demo app.\n", encoding="utf-8")
    (project_dir / "app.py").write_text("def greet(name):\n    return name\n", encoding="utf-8")

    service = DocumentationService()
    monkeypatch.setattr(service, "uploads_dir", tmp_path)

    result = service.generate_documentation("demo", documentation_types=["README"], prompt="Create docs")

    assert result["status"] == "success"
    assert "Demo Project" in result["markdown"]


def test_security_scan_service_returns_expected_schema(tmp_path, monkeypatch):
    project_dir = tmp_path / "demo"
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "app.py").write_text("import os\n\nos.system('echo hi')\n", encoding="utf-8")

    service = SecurityScanService()
    monkeypatch.setattr(service, "uploads_dir", tmp_path)

    result = service.scan_project("demo")

    assert result["status"] == "success"
    assert result["files_scanned"] == 1
    assert "recommendations" in result
    assert result["findings"][0]["file_path"] == "app.py"


def test_test_generation_service_returns_fallback_code(tmp_path, monkeypatch):
    project_dir = tmp_path / "demo"
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "app.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")

    service = TestGenerationService()
    monkeypatch.setattr(service, "uploads_dir", tmp_path)

    result = service.generate_tests("demo", "app.py", framework="pytest", prompt="Generate tests")

    assert result["status"] == "success"
    assert "def test_" in result["code"]
