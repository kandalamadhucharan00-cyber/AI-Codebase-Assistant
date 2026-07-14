import pathlib
from typing import Dict, Any
from app.core.logging_config import logger

# Map file extensions to human-readable programming languages
LANGUAGE_MAP: Dict[str, str] = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".java": "Java",
    ".cpp": "C++",
    ".c": "C",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
    ".rb": "Ruby",
    ".swift": "Swift",
    ".kt": "Kotlin",
    ".scala": "Scala",
    ".sql": "SQL",
    ".html": "HTML",
    ".css": "CSS",
    ".scss": "CSS",
    ".json": "JSON",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".xml": "XML",
    ".md": "Markdown",
    ".txt": "Text"
}

def detect_language(file_path: pathlib.Path) -> str:
    """
    Detects the programming or markup language from a file name/extension.
    """
    if file_path.name == "Dockerfile":
        return "Unknown" # Mapped to Unknown as per strict spec list
        
    ext = file_path.suffix.lower()
    return LANGUAGE_MAP.get(ext, "Unknown")

def read_source_file(project_id: str, file_path: pathlib.Path, relative_path: pathlib.Path) -> Dict[str, Any]:
    """
    Reads file content and returns metadata:
    - project_id
    - file_name
    - relative_path
    - absolute_path
    - extension
    - language
    - size
    - number_of_lines
    - last_modified
    - content
    """
    absolute_path = file_path.resolve()
    file_name = file_path.name
    extension = file_path.suffix
    language = detect_language(file_path)
    
    stat = file_path.stat()
    size = stat.st_size
    last_modified = stat.st_mtime
    
    content = ""
    number_of_lines = 0
    
    logger.info(f"Reading file: {file_name}")
    
    try:
        # Read text file content safely handling non-UTF-8 encoding anomalies
        with open(absolute_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
            number_of_lines = len(content.splitlines())
    except Exception as e:
        logger.error(f"Failed to read file contents at {absolute_path}: {e}")
        
    return {
        "project_id": project_id,
        "file_name": file_name,
        "relative_path": str(relative_path.as_posix()), # Normalize path string separators to forward slashes
        "absolute_path": str(absolute_path.as_posix()),
        "extension": extension,
        "language": language,
        "size": size,
        "number_of_lines": number_of_lines,
        "last_modified": last_modified,
        "content": content
    }
