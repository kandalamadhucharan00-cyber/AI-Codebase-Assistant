from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class LargestFileMetadata(BaseModel):
    """
    Metadata representation of the largest file found in the scan.
    """
    file_name: str = Field(..., description="Name of the file")
    relative_path: str = Field(..., description="Relative path of the file from project root")
    size: int = Field(..., description="Size of the file in bytes")

class ScanResponse(BaseModel):
    """
    Pydantic schema representing the response of a successful project directory scan.
    """
    status: str = Field(..., description="Status of the operation, e.g. success")
    project_id: str = Field(..., description="UUID of the scanned project")
    total_folders_scanned: int = Field(..., description="Total number of folders visited during scanning")
    total_files: int = Field(..., description="Total files encountered in active directories")
    supported_files: int = Field(..., description="Total files matching supported source code types")
    ignored_files: int = Field(..., description="Total files ignored (binary or other formats)")
    largest_file: Optional[LargestFileMetadata] = Field(None, description="Metadata of the largest file found")
    average_file_size: float = Field(..., description="Average size of supported files in bytes")
    language_distribution: Dict[str, int] = Field(..., description="Distribution of files by language")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "project_id": "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
                "total_folders_scanned": 12,
                "total_files": 125,
                "supported_files": 94,
                "ignored_files": 31,
                "largest_file": {
                    "file_name": "main.py",
                    "relative_path": "src/main.py",
                    "size": 45120
                },
                "average_file_size": 1204.5,
                "language_distribution": {
                    "Python": 35,
                    "JavaScript": 20,
                    "Markdown": 5,
                    "JSON": 12
                }
            }
        }
