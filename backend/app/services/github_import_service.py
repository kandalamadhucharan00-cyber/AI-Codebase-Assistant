import os
import re
import shutil
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse

import git

from app.core.logging_config import logger
from app.services.indexing_service import run_project_indexing
from app.services.scanner_service import run_project_scan
from app.utils.file_filter import IGNORED_DIRECTORIES

UPLOADS_DIR = Path(__file__).resolve().parent.parent / "uploads"
MAX_REPOSITORY_SIZE_MB = int(os.getenv("GITHUB_IMPORT_MAX_SIZE_MB", "250"))


class GitHubImportError(Exception):
    pass


class GitHubImportService:
    def __init__(self) -> None:
        self.uploads_dir = UPLOADS_DIR
        self.uploads_dir.mkdir(parents=True, exist_ok=True)

    def validate_repository_url(self, repository_url: str) -> Dict[str, str]:
        if not repository_url or not repository_url.strip():
            raise GitHubImportError("Repository URL is required")

        normalized = repository_url.strip()
        parsed = urlparse(normalized)
        if parsed.scheme not in {"http", "https"}:
            raise GitHubImportError("Repository URL must use http or https")

        if parsed.netloc.lower() != "github.com":
            raise GitHubImportError("Only public GitHub repositories are supported")

        path_parts = [part for part in parsed.path.split("/") if part]
        if len(path_parts) < 2:
            raise GitHubImportError("Invalid GitHub repository URL")

        owner = path_parts[0]
        repo = path_parts[1].removesuffix(".git")
        if not owner or not repo or re.search(r"[^a-zA-Z0-9._-]", owner) or re.search(r"[^a-zA-Z0-9._-]", repo):
            raise GitHubImportError("Invalid GitHub repository URL")

        return {"owner": owner, "repository": repo}

    def import_repository(self, repository_url: str) -> Dict[str, Any]:
        metadata = self.validate_repository_url(repository_url)
        project_id = str(uuid.uuid4())
        project_dir = self.uploads_dir / project_id
        project_dir.mkdir(parents=True, exist_ok=True)

        clone_url = repository_url.strip()
        logger.info(f"Importing GitHub repository {clone_url} into {project_dir}")

        try:
            git.Repo.clone_from(clone_url, project_dir, depth=1, multi_options=["--single-branch"])
        except git.exc.GitCommandError as exc:
            logger.error(f"Git clone failed for {clone_url}: {exc}")
            if project_dir.exists():
                shutil.rmtree(project_dir, ignore_errors=True)
            if "not found" in str(exc).lower() or "repository" in str(exc).lower():
                raise GitHubImportError("Repository not found or is not public") from exc
            raise GitHubImportError("Clone failed") from exc
        except Exception as exc:
            logger.error(f"Clone unexpected error: {exc}")
            if project_dir.exists():
                shutil.rmtree(project_dir, ignore_errors=True)
            raise GitHubImportError("Clone failed") from exc

        try:
            self._cleanup_repository(project_dir)
            self._enforce_size_limit(project_dir)
            run_project_scan(project_id)
            run_project_indexing(project_id)
        except Exception as exc:
            logger.exception(f"Repository import processing failed for {project_id}: {exc}")
            if project_dir.exists():
                shutil.rmtree(project_dir, ignore_errors=True)
            raise GitHubImportError("Repository import failed") from exc

        return {
            "status": "success",
            "project_id": project_id,
            "repository": metadata["repository"],
            "owner": metadata["owner"],
            "message": "Repository imported successfully"
        }

    def _cleanup_repository(self, project_dir: Path) -> None:
        for path in [project_dir / ".git", project_dir / "node_modules", project_dir / "venv", project_dir / "env", project_dir / "build", project_dir / "dist", project_dir / "target", project_dir / "__pycache__"]:
            if path.exists():
                if path.is_dir():
                    shutil.rmtree(path, ignore_errors=True)
                else:
                    path.unlink(missing_ok=True)

        for root, dirs, files in os.walk(project_dir):
            for dirname in list(dirs):
                if dirname in IGNORED_DIRECTORIES:
                    dirs.remove(dirname)
            for filename in files:
                if filename.endswith(".pyc"):
                    os.remove(os.path.join(root, filename))

    def _enforce_size_limit(self, project_dir: Path) -> None:
        total_bytes = 0
        for path in project_dir.rglob("*"):
            if path.is_file():
                total_bytes += path.stat().st_size
        size_mb = total_bytes / (1024 * 1024)
        if size_mb > MAX_REPOSITORY_SIZE_MB:
            raise GitHubImportError("Repository exceeds the configured size limit")
