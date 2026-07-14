import pathlib
import zipfile
from typing import Set
from app.core.logging_config import logger

# Set of directory names to skip/remove during project extraction
IGNORED_FOLDERS: Set[str] = {
    "node_modules",
    "venv",
    ".git",
    "__pycache__",
    "dist",
    "build",
    "target"
}

def validate_zip(file_path: pathlib.Path) -> None:
    """
    Validates if the file is a valid ZIP archive and contains files.
    Raises ValueError with specific messages to match API specs.
    """
    if not zipfile.is_zipfile(file_path):
        raise ValueError("Invalid ZIP archive.")
        
    try:
        with zipfile.ZipFile(file_path, "r") as zip_ref:
            namelist = zip_ref.namelist()
            if not namelist:
                raise ValueError("ZIP archive is empty.")
    except zipfile.BadZipFile:
        raise ValueError("Invalid ZIP archive.")

def extract_zip_securely(zip_file_path: pathlib.Path, target_dir: pathlib.Path) -> None:
    """
    Extracts the ZIP archive to target_dir.
    Guards against Zip Slip directory traversal vulnerabilities.
    Skips files located within any ignored folder paths (e.g., node_modules, venv).
    """
    target_dir = target_dir.resolve()
    
    with zipfile.ZipFile(zip_file_path, "r") as zip_ref:
        for member in zip_ref.infolist():
            member_path = pathlib.Path(member.filename)
            
            # Resolve destination absolute path
            destination = (target_dir / member_path).resolve()
            
            # Zip Slip Defense: Ensure the destination path stays strictly inside target_dir
            if not (destination == target_dir or target_dir in destination.parents):
                logger.warning(
                    f"Zip Slip attack vector detected! "
                    f"Blocked member path: '{member.filename}' resolving to '{destination}'"
                )
                raise PermissionError("Attempted Zip Slip attack detected.")
            
            # Ignore List Filter: Skip files belonging to node_modules, venv, etc.
            if any(part in IGNORED_FOLDERS for part in member_path.parts):
                logger.debug(f"Filtering ignored member: {member.filename}")
                continue
                
            if member.is_dir():
                destination.mkdir(parents=True, exist_ok=True)
            else:
                # Ensure parents of files are created
                destination.parent.mkdir(parents=True, exist_ok=True)
                with zip_ref.open(member) as source, open(destination, "wb") as target:
                    target.write(source.read())
