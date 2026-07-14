from fastapi import APIRouter, UploadFile, File, HTTPException, status
from app.services.upload_service import process_project_upload
from app.schemas.upload_schema import UploadSuccessResponse
from app.core.logging_config import logger

router = APIRouter()

# Max file size: 100 MB (100 * 1024 * 1024 bytes)
MAX_FILE_SIZE = 100 * 1024 * 1024

@router.post(
    "/upload", 
    response_model=UploadSuccessResponse,
    status_code=status.HTTP_200_OK,
    summary="Upload and extract software project ZIP",
    description="Accepts a multipart file upload of a ZIP file, validates it, and extracts it securely."
)
async def upload_project(file: UploadFile = File(...)):
    """
    HTTP POST endpoint for project zip upload and extraction.
    """
    # 1. Validate file extension (Only ZIP files)
    filename = file.filename or ""
    if not filename.lower().endswith(".zip"):
        logger.warning(f"Rejected upload attempt of invalid file format: {filename}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Only ZIP files are allowed."
        )
        
    # 2. Check file size (Ensure it doesn't exceed 100MB)
    file.file.seek(0, 2) # Seek to end of the file
    file_size = file.file.tell() # Get cursor position (size in bytes)
    file.file.seek(0) # Reset file cursor position to start
    
    if file_size > MAX_FILE_SIZE:
        logger.warning(f"Rejected upload of {filename}: size {file_size} bytes exceeds 100MB threshold.")
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, 
            detail="ZIP file exceeds 100MB."
        )
        
    # 3. Process the file
    try:
        response = await process_project_upload(file)
        return response
    except ValueError as ve:
        # ValueError handles ZIP structure errors ("Invalid ZIP archive.", "ZIP archive is empty.")
        logger.warning(f"Validation failure during upload processing: {ve}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ve)
        )
    except PermissionError as pe:
        # PermissionError handles security violations like Zip Slip attacks
        logger.error(f"Security policy violation during upload: {pe}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid ZIP archive." # Return generic invalid zip for security obscuring
        )
    except Exception as e:
        logger.exception(f"Unexpected system error processing upload: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while processing the project upload."
        )
