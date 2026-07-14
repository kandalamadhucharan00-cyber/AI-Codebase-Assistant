from pydantic import BaseModel, Field

class UploadSuccessResponse(BaseModel):
    """
    Pydantic schema representing a successful project ZIP upload response.
    """
    status: str = Field(..., description="Status of the operation, e.g. success")
    project_id: str = Field(..., description="The unique project identifier generated (UUID4)")
    project_name: str = Field(..., description="The original filename of the uploaded ZIP file")
    message: str = Field(..., description="Detailed status message")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "project_id": "e4b50cde-0c33-4f93-9c88-bb736c4b22f0",
                "project_name": "ai-codebase-assistant.zip",
                "message": "Project uploaded successfully"
            }
        }
