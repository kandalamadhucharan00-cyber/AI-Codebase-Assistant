import pathlib
import uuid
import shutil
from fastapi import UploadFile
from app.core.logging_config import logger
from app.utils.zip_utils import validate_zip, extract_zip_securely
from app.schemas.upload_schema import UploadSuccessResponse

# Target uploads directory path: backend/app/uploads/
UPLOADS_DIR = pathlib.Path(__file__).resolve().parent.parent / "uploads"

async def process_project_upload(file: UploadFile) -> UploadSuccessResponse:
    """
    Coordinates project upload and extraction:
    1. Generates a unique UUID4 project ID.
    2. Creates a folder for the project: uploads/{project_uuid}/.
    3. Saves the ZIP file locally.
    4. Validates the ZIP file.
    5. Extracts the ZIP, ignoring configured directories.
    6. Deletes the original ZIP file after extraction.
    7. Cleans up folders if an error occurs.
    """
    project_id = str(uuid.uuid4())
    project_dir = UPLOADS_DIR / project_id
    project_dir.mkdir(parents=True, exist_ok=True)
    
    # Path where the temporary uploaded ZIP file is saved
    temp_zip_path = project_dir / f"{project_id}.zip"
    
    try:
        logger.info(f"Saving uploaded archive for project {project_id} to temporary file...")
        
        # Save file contents in chunks to be memory efficient
        with open(temp_zip_path, "wb") as buffer:
            while chunk := await file.read(1024 * 1024):  # 1MB chunks
                buffer.write(chunk)
                
        # Validate that the file is a valid and non-empty ZIP file
        validate_zip(temp_zip_path)
        
        # Perform secure extraction
        logger.info(f"Extracting ZIP securely for project {project_id}...")
        extract_zip_securely(temp_zip_path, project_dir)
        
        logger.info(f"Project {project_id} extracted successfully. Cleaning up temp ZIP file.")
        
        return UploadSuccessResponse(
            status="success",
            project_id=project_id,
            project_name=file.filename or "unknown",
            message="Project uploaded successfully"
        )
        
    except Exception as e:
        # Clean up directory and files on any failure
        logger.error(f"Error during project extraction for {project_id}: {e}")
        if project_dir.exists():
            shutil.rmtree(project_dir)
        raise e
        
    finally:
        # Clean up the ZIP file if it still exists
        if temp_zip_path.exists():
            try:
                temp_zip_path.unlink()
            except Exception as cleanup_err:
                logger.error(f"Failed to delete temporary zip file {temp_zip_path}: {cleanup_err}")
                
# Ensure root uploads folder exists on startup
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
