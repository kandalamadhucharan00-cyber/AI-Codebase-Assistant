from typing import List

from app.core.logging_config import logger

try:
    from sentence_transformers import SentenceTransformer
except Exception:  # pragma: no cover - optional dependency fallback
    SentenceTransformer = None

class EmbeddingService:
    """
    Singleton service that wraps SentenceTransformer to generate embeddings locally.
    Reuses the model across calls to prevent loading overhead.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(EmbeddingService, cls).__new__(cls, *args, **kwargs)
            cls._instance._model = None
        return cls._instance

    @property
    def model(self):
        if self._model is None:
            if SentenceTransformer is None:
                logger.warning("sentence-transformers is not available; falling back to lexical search behavior.")
                self._model = None
                return None
            logger.info("Initializing SentenceTransformer model 'sentence-transformers/all-MiniLM-L6-v2'...")
            self._model = SentenceTransformer("all-MiniLM-L6-v2")
            logger.info("SentenceTransformer model loaded successfully.")
        return self._model

    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generates similarity search embeddings in batches.
        """
        if not texts:
            return []
        
        logger.info(f"Generating embeddings for {len(texts)} chunks...")
        if self.model is None:
            return [[0.0] * 1 for _ in texts]
        embeddings = self.model.encode(texts, batch_size=32, show_progress_bar=False)
        return [emb.tolist() for emb in embeddings]
        
    def generate_query_embedding(self, text: str) -> List[float]:
        """
        Generates query embedding for similarity lookup.
        """
        logger.info("Generating embedding for user query...")
        if self.model is None:
            return [0.0]
        embedding = self.model.encode(text, show_progress_bar=False)
        return embedding.tolist()
