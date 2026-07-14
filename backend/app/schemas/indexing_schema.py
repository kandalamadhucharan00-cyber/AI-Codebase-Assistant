from pydantic import BaseModel, Field

class IndexingResponse(BaseModel):
    """
    Pydantic schema representing a successful codebase indexing operation response.
    """
    status: str = Field(..., description="Status of the operation, e.g. success")
    project_id: str = Field(..., description="UUID of the indexed project")
    files_processed: int = Field(..., description="Total number of files parsed and indexed")
    chunks_created: int = Field(..., description="Total text chunks generated")
    embeddings_generated: int = Field(..., description="Total vector embeddings generated")
    stored_in_vector_db: int = Field(..., description="Total vector records successfully committed to the database")
    collection: str = Field("codebase_chunks", description="Name of vector collection storing the chunks")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "project_id": "e4b50cde-0c33-4f93-9c88-bb736c4b22f0",
                "files_processed": 83,
                "chunks_created": 1943,
                "embeddings_generated": 1943,
                "stored_in_vector_db": 1943,
                "collection": "codebase_chunks"
            }
        }
