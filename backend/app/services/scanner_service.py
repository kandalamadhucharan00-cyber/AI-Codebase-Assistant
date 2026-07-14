import pathlib
import uuid
from typing import Dict, Any, List
from app.core.logging_config import logger
from app.utils.file_filter import is_ignored_directory, is_supported_file
from app.utils.file_reader import read_source_file

# Resolve uploads folder path: backend/app/uploads/
UPLOADS_DIR = pathlib.Path(__file__).resolve().parent.parent / "uploads"

def validate_project_id(project_id: str) -> None:
    """
    Validates if the project_id string matches a standard UUID4 pattern or is a folder-name-based project identifier.
    Raises ValueError with a specific message on invalid formats.
    """
    if not project_id or not isinstance(project_id, str):
        raise ValueError("Invalid project ID")

    try:
        val = uuid.UUID(project_id)
        if val.version != 4:
            raise ValueError("Invalid project ID")
    except ValueError:
        if not project_id.replace("-", "").isalnum():
            raise ValueError("Invalid project ID")

def run_project_scan(project_id: str) -> Dict[str, Any]:
    """
    Scans the extracted codebase folder.
    - Resolves file paths.
    - Skips ignored directories.
    - Aggregates file stats and language distribution.
    - Extracts source code contents.
    """
    # 1. Validation checks
    validate_project_id(project_id)
    
    project_path = UPLOADS_DIR / project_id
    if not project_path.exists() or not project_path.is_dir():
        raise FileNotFoundError("Project not found")
        
    logger.info(f"Project scanning started for project: {project_id}")
    
    total_folders = 0
    total_files = 0
    supported_files_count = 0
    ignored_files_count = 0
    
    file_metadata_list: List[Dict[str, Any]] = []
    largest_file_name = ""
    largest_file_path = ""
    largest_file_size = -1
    total_size = 0
    language_distribution: Dict[str, int] = {}
    
    # Recursive walker using pathlib
    def _walk_directory(current_path: pathlib.Path) -> None:
        nonlocal total_folders, total_files, supported_files_count, ignored_files_count, largest_file_name, largest_file_path, largest_file_size, total_size
        
        logger.info(f"Scanning folder: {current_path.as_posix()}")
        total_folders += 1
        
        try:
            # Sort items to keep scanning order deterministic
            for item in sorted(current_path.iterdir(), key=lambda x: x.name.lower()):
                if item.is_dir():
                    if is_ignored_directory(item.name):
                        logger.info(f"Skipping ignored folder: {item.name}")
                    else:
                        _walk_directory(item)
                elif item.is_file():
                    total_files += 1
                    relative_path = item.relative_to(project_path)
                    
                    if is_supported_file(item):
                        supported_files_count += 1
                        
                        # Read contents and calculate metadata
                        meta = read_source_file(project_id, item, relative_path)
                        file_metadata_list.append(meta)
                        
                        # Update sizes and largest file records
                        size = meta["size"]
                        total_size += size
                        if size > largest_file_size:
                            largest_file_size = size
                            largest_file_name = meta["file_name"]
                            largest_file_path = meta["relative_path"]
                            
                        # Update language distribution
                        lang = meta["language"]
                        language_distribution[lang] = language_distribution.get(lang, 0) + 1
                    else:
                        logger.info(f"Skipping unsupported file: {item.name}")
                        ignored_files_count += 1
        except PermissionError as pe:
            logger.error(f"Permission denied accessing path {current_path}: {pe}")
        except Exception as e:
            logger.error(f"Error occurred while scanning directory {current_path}: {e}")
            
    _walk_directory(project_path)
    
    logger.info(f"Project scanning completed for project: {project_id}")
    
    # Statistics finalization
    avg_size = 0.0
    if supported_files_count > 0:
        avg_size = float(total_size / supported_files_count)
        
    largest_file = None
    if largest_file_size >= 0:
        largest_file = {
            "file_name": largest_file_name,
            "relative_path": largest_file_path,
            "size": largest_file_size
        }
        
    return {
        "status": "success",
        "project_id": project_id,
        "total_folders_scanned": total_folders,
        "total_files": total_files,
        "supported_files": supported_files_count,
        "ignored_files": ignored_files_count,
        "largest_file": largest_file,
        "average_file_size": avg_size,
        "language_distribution": language_distribution,
        "files": file_metadata_list
    }
