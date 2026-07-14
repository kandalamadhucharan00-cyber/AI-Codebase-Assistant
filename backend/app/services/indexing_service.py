from typing import Dict, Any, List
from app.core.logging_config import logger
from app.services.scanner_service import run_project_scan, validate_project_id
from app.rag.chunker import CodeChunker
from app.rag.embedding_service import EmbeddingService
from app.rag.vector_store import VectorStore
from app.schemas.indexing_schema import IndexingResponse

def run_project_indexing(project_id: str) -> IndexingResponse:
    """
    Orchestrates the indexing process for a project:
    1. Validates the project ID format.
    2. Runs directory scanning to locate all supported files.
    3. Chunks the source files intelligently.
    4. Generates batch embeddings for all chunks.
    5. Saves chunks, embeddings, and metadata to ChromaDB.
    """
    logger.info(f"Indexing Started for project: {project_id}")
    
    # 1. Validate project ID format
    validate_project_id(project_id)
    
    # 2. Retrieve files using scanner service
    scan_results = run_project_scan(project_id)
    files = scan_results.get("files", [])
    
    if not files:
        logger.warning(f"No files found or parsed during scanning for project: {project_id}")
        return IndexingResponse(
            status="success",
            project_id=project_id,
            files_processed=0,
            chunks_created=0,
            embeddings_generated=0,
            stored_in_vector_db=0,
            collection="codebase_chunks"
        )
        
    # 3. Chunk source code
    logger.info("Chunking Started...")
    chunker = CodeChunker()
    all_chunks: List[Dict[str, Any]] = []
    
    for file_meta in files:
        file_chunks = chunker.chunk_file(file_meta)
        all_chunks.extend(file_chunks)
        
    logger.info(f"Chunking Completed. Created {len(all_chunks)} chunks.")
    
    if not all_chunks:
        return IndexingResponse(
            status="success",
            project_id=project_id,
            files_processed=len(files),
            chunks_created=0,
            embeddings_generated=0,
            stored_in_vector_db=0,
            collection="codebase_chunks"
        )
        
    # 4. Generate embeddings
    logger.info("Embedding Generation Started...")
    texts = [chunk["chunk_text"] for chunk in all_chunks]
    
    embedding_service = EmbeddingService()
    embeddings = embedding_service.generate_embeddings(texts)
    logger.info(f"Embedding Generated for {len(embeddings)} chunks.")
    
    # 5. Store vectors inside ChromaDB
    logger.info("Vector database storage started...")
    ids: List[str] = []
    documents: List[str] = []
    metadatas: List[Dict[str, Any]] = []
    
    for chunk in all_chunks:
        # Unique ID pattern: project_id + "_" + chunk_id
        chunk_id = chunk["chunk_id"]
        unique_id = f"{project_id}_{chunk_id}"
        
        # Build metadata copy excluding text representation
        meta = {k: v for k, v in chunk.items() if k != "chunk_text"}
        
        ids.append(unique_id)
        documents.append(chunk["chunk_text"])
        metadatas.append(meta)
        
    vector_store = VectorStore()
    vector_store.store_chunks(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )
    
    logger.info("Stored in ChromaDB.")
    logger.info(f"Indexing Completed for project: {project_id}")
    
    return IndexingResponse(
        status="success",
        project_id=project_id,
        files_processed=len(files),
        chunks_created=len(all_chunks),
        embeddings_generated=len(embeddings),
        stored_in_vector_db=len(all_chunks),
        collection="codebase_chunks"
    )
