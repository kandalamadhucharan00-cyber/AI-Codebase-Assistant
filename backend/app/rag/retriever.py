from typing import List, Dict, Any, Tuple
from app.rag.embedding_service import EmbeddingService
from app.rag.vector_store import VectorStore
from app.core.logging_config import logger

class CodebaseRetriever:
    """
    Retriever that converts the question to embedding, performs similarity search
    in ChromaDB, filters duplicate chunks, and evaluates confidence scores.
    """
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def retrieve_context(self, project_id: str, question: str, top_n: int = 5) -> Tuple[List[Dict[str, Any]], str]:
        """
        Retrieves top_n semantically similar codebase chunks for a project query.
        Returns a tuple of (unique_chunks, confidence_score).
        """
        logger.info(f"Similarity Search: Generating embedding query for question: '{question}'")
        query_embedding = self.embedding_service.generate_query_embedding(question)
        
        # Query ChromaDB codebase_chunks collection
        logger.info("Similarity Search: Querying ChromaDB...")
        raw_results = self.vector_store.similarity_search(
            project_id=project_id,
            query_embedding=query_embedding,
            top_n=top_n
        )
        
        logger.info(f"Chunks Retrieved: Found {len(raw_results)} matching chunks.")
        
        # Filter duplicate chunks (if any) and compile unique context list
        unique_chunks: List[Dict[str, Any]] = []
        seen_ids = set()
        min_distance = 2.0 # Cosine distance max is 2.0
        
        for result in raw_results:
            doc_id = result["id"]
            if doc_id not in seen_ids:
                seen_ids.add(doc_id)
                unique_chunks.append(result)
                
                # Capture the closest distance (smallest cosine distance)
                dist = result["distance"]
                if dist < min_distance:
                    min_distance = dist
                    
        # Map distance to confidence
        # ChromaDB cosine distance: distance = 1.0 - cosine_similarity
        # distance <= 0.4 -> similarity >= 0.6 -> High
        # distance <= 0.6 -> similarity >= 0.4 -> Medium
        # else -> Low
        if not unique_chunks:
            confidence = "Low"
        elif min_distance <= 0.40:
            confidence = "High"
        elif min_distance <= 0.60:
            confidence = "Medium"
        else:
            confidence = "Low"
            
        logger.info(f"Retrieval complete. Confidence: {confidence} (Min Distance: {min_distance:.4f})")
        return unique_chunks, confidence
