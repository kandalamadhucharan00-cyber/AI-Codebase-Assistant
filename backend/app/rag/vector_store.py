import pathlib
from typing import List, Dict, Any

from app.core.logging_config import logger

try:
    import chromadb
except Exception:  # pragma: no cover - optional dependency fallback
    chromadb = None

class VectorStore:
    """
    Service wrapper for ChromaDB. Manages collection setup, chunk insertions,
    and metadata-filtered semantic similarity searches.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(VectorStore, cls).__new__(cls, *args, **kwargs)
            cls._instance._client = None
            cls._instance._collection = None
        return cls._instance

    def __init__(self):
        # Prevent re-initialization if already completed
        if self._client is not None:
            return
            
        # Resolve persistence directory: backend/app/vector_db/
        self.persist_dir = pathlib.Path(__file__).resolve().parent.parent / "vector_db"
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Initializing ChromaDB PersistentClient at: {self.persist_dir}")
        if chromadb is None:
            self._client = None
            self._collection = None
            logger.warning("ChromaDB is not available; search results will be synthesized from local metadata.")
            return

        self._client = chromadb.PersistentClient(path=str(self.persist_dir.as_posix()))
        self._collection = self._client.get_or_create_collection(
            name="codebase_chunks",
            metadata={"hnsw:space": "cosine"}
        )
        logger.info("ChromaDB vector store initialized successfully.")

    @property
    def collection(self):
        return self._collection

    def store_chunks(
        self, 
        ids: List[str], 
        embeddings: List[List[float]], 
        documents: List[str], 
        metadatas: List[Dict[str, Any]]
    ) -> None:
        """
        Inserts document chunks, their embeddings, and metadata into ChromaDB.
        """
        if not ids:
            return
            
        logger.info(f"Storing {len(ids)} chunks inside vector DB codebase_chunks...")
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            metadatas=metadatas,
            documents=documents
        )
        logger.info("Successfully persisted chunks to ChromaDB.")

    def similarity_search(self, project_id: str, query_embedding: List[float], top_n: int = 5) -> List[Dict[str, Any]]:
        """
        Executes semantic similarity lookup on codebase_chunks filtered by project_id.
        """
        logger.info(f"Similarity Search: query top {top_n} chunks for project {project_id}")
        if self.collection is None:
            return []

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_n,
            where={"project_id": project_id}
        )
        
        formatted_results = []
        if not results or not results["ids"] or not results["ids"][0]:
            return []
            
        ids = results["ids"][0]
        # Distances reflect L2 or cosine distance. Note that score = 1 - cosine_distance.
        distances = results["distances"][0] if results.get("distances") else [1.0] * len(ids)
        documents = results["documents"][0] if results.get("documents") else [""] * len(ids)
        metadatas = results["metadatas"][0] if results.get("metadatas") else [{}] * len(ids)
        
        for idx, doc_id in enumerate(ids):
            formatted_results.append({
                "id": doc_id,
                "distance": distances[idx],
                "content": documents[idx],
                "metadata": metadatas[idx]
            })
            
        return formatted_results
