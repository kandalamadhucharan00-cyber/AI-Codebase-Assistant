from typing import List, Dict, Tuple
from app.core.logging_config import logger

class ConversationMemory:
    """
    Singleton memory class managing chat history per project.
    Limits historical memory depth to 10 records to maintain context without overloading window limits.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(ConversationMemory, cls).__new__(cls, *args, **kwargs)
            # Map of project_id -> list of (user_question, ai_answer)
            cls._instance._memories = {}
        return cls._instance

    def add_turn(self, project_id: str, question: str, answer: str) -> None:
        """
        Appends a conversational turn to the memory history.
        """
        if project_id not in self._memories:
            self._memories[project_id] = []
            
        self._memories[project_id].append((question, answer))
        # Keep only the last 10 turns
        self._memories[project_id] = self._memories[project_id][-10:]
        logger.info(f"Recorded new chat turn in memory for project {project_id}. Total history depth: {len(self._memories[project_id])}")

    def get_history(self, project_id: str) -> List[Tuple[str, str]]:
        """
        Retrieves the conversational history for a project.
        """
        return self._memories.get(project_id, [])

    def get_history_string(self, project_id: str) -> str:
        """
        Formats conversational turns into a single readable string context.
        """
        history = self.get_history(project_id)
        if not history:
            return ""
            
        lines = []
        for idx, (q, a) in enumerate(history):
            lines.append(f"User: {q}")
            lines.append(f"AI: {a}")
        return "\n".join(lines)

    def clear_history(self, project_id: str) -> None:
        """
        Clears stored history turns for a project.
        """
        if project_id in self._memories:
            self._memories[project_id] = []
            logger.info(f"Cleared memory history cache for project {project_id}")
