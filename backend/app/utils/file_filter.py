import pathlib
from typing import Set

# Folders to skip during the recursive codebase scan
IGNORED_DIRECTORIES: Set[str] = {
    "node_modules",
    "venv",
    "env",
    ".git",
    ".idea",
    ".vscode",
    "dist",
    "build",
    "target",
    "__pycache__",
    "coverage",
    ".next",
    ".cache"
}

# Supported codebase source file extensions
SUPPORTED_EXTENSIONS: Set[str] = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".cpp", ".c",
    ".cs", ".go", ".rs", ".php", ".rb", ".swift", ".kt", ".scala",
    ".sql", ".html", ".css", ".scss", ".json", ".yaml", ".yml",
    ".xml", ".md", ".txt"
}

# Supported codebase source filenames (exact match)
SUPPORTED_FILENAMES: Set[str] = {
    "Dockerfile",
    ".env.example"
}

# Standard binary/archive extensions that must be ignored
IGNORED_EXTENSIONS: Set[str] = {
    ".exe", ".dll", ".so", ".png", ".jpg", ".jpeg", ".gif",
    ".ico", ".mp4", ".mp3", ".pdf", ".zip", ".rar", ".7z",
    ".db", ".sqlite"
}

def is_ignored_directory(dir_name: str) -> bool:
    """
    Checks if a directory name is on the codebase ignore list.
    """
    return dir_name in IGNORED_DIRECTORIES

def is_supported_file(file_path: pathlib.Path) -> bool:
    """
    Determines whether a file path points to a supported source code file.
    Matches against both supported extensions and exact filenames.
    """
    filename = file_path.name
    if filename in SUPPORTED_FILENAMES:
        return True
        
    ext = file_path.suffix.lower()
    return ext in SUPPORTED_EXTENSIONS
