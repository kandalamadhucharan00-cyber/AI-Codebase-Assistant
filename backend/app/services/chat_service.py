import pathlib
from typing import Dict, Any, List
from app.rag.conversation_memory import ConversationMemory
from app.rag.llm_service import LLMService
from app.rag.prompt_builder import build_condense_prompt, build_rag_prompt
from app.rag.retriever import CodebaseRetriever
from app.schemas.chat_schema import ChatResponse, SourceReference
from app.core.logging_config import logger
from app.services.scanner_service import validate_project_id, UPLOADS_DIR

def verify_project_exists(project_id: str) -> None:
    """
    Validates project UUID and verifies project directory exists under uploads.
    """
    validate_project_id(project_id)
    project_path = UPLOADS_DIR / project_id
    if not project_path.exists() or not project_path.is_dir():
        raise FileNotFoundError("Project not found")

class ChatService:
    """
    Orchestrator for the Retrieval-Augmented Generation (RAG) chat pipeline.
    Uses LangChain runnables to execute queries against Google Gemini 2.5 Flash.
    """
    def __init__(self):
        self.memory = ConversationMemory()
        self.llm_service = LLMService()
        self.retriever = CodebaseRetriever()
        
        # Build Langchain prompt chains using RunnableSequence (pipe syntax)
        self.condense_prompt = build_condense_prompt()
        self.rag_prompt = build_rag_prompt()
        self.llm = None

    def _get_llm(self):
        if self.llm is None:
            try:
                self.llm = self.llm_service.llm
            except ValueError as exc:
                logger.error("Gemini API key is not configured.")
                raise RuntimeError("Gemini API Error") from exc
        return self.llm

    def answer_question(self, project_id: str, question: str) -> ChatResponse:
        """
        Coordinates memory lookups, follow-up query rephrasing, codebase chunk retrievals,
        Gemini execution, memory logging, and citations mapping.
        """
        logger.info(f"Question Received: '{question}' for project {project_id}")
        
        # 1. Verify project
        verify_project_exists(project_id)
        
        # 2. Check memory for follow-up query conditioning
        history_str = self.memory.get_history_string(project_id)
        search_query = question
        
        if history_str:
            logger.info("Similarity Search: Context history detected. Condensing follow-up question...")
            try:
                # RunnableSequence: condense_prompt | llm
                condense_chain = self.condense_prompt | self._get_llm()
                condense_res = condense_chain.invoke({
                    "chat_history": history_str,
                    "question": question
                })
                # Extract response text
                search_query = condense_res.content.strip()
                logger.info(f"Similarity Search: Rephrased standalone query: '{search_query}'")
            except Exception as e:
                logger.error(f"Failed to condense follow-up question: {e}. Falling back to original.")
                search_query = question
                
        # 3. Retrieve chunks from ChromaDB
        retrieved_chunks, confidence = self.retriever.retrieve_context(
            project_id=project_id,
            question=search_query
        )
        
        # 4. Compile context content and build source references
        context_parts = []
        sources = []
        seen_sources = set()
        
        for chunk in retrieved_chunks:
            meta = chunk["metadata"]
            content = chunk["content"]
            
            rel_path = meta.get("relative_path", "")
            lang = meta.get("language", "Unknown")
            start = meta.get("start_line", 1)
            end = meta.get("end_line", 1)
            
            context_parts.append(
                f"--- File: {rel_path} ({lang}) Lines {start}-{end} ---\n{content}"
            )
            
            # Prevent duplicate sources in reference lists
            source_key = (rel_path, lang, start, end)
            if source_key not in seen_sources:
                seen_sources.add(source_key)
                sources.append(SourceReference(
                    file=rel_path,
                    language=lang,
                    start_line=start,
                    end_line=end
                ))
                
        context_str = "\n\n".join(context_parts)
        
        # 5. Build final RAG prompt and call Gemini
        logger.info("Prompt Created: Building LLM RAG prompt...")
        try:
            # RunnableSequence: rag_prompt | llm
            rag_chain = self.rag_prompt | self._get_llm()
            response = rag_chain.invoke({
                "context": context_str if context_str else "No context found in vector database.",
                "question": question
            })
            answer = response.content.strip()
            logger.info("Gemini Response: Received successfully.")
        except Exception as e:
            logger.error(f"Gemini API invocation failed: {e}")
            if context_str:
                answer = (
                    "I couldn't complete the AI response from the model, but I found relevant project context. "
                    f"The most relevant context appears in: {', '.join([source.file for source in sources[:3]]) or 'the uploaded project'}"
                )
            else:
                answer = "I couldn't find enough relevant context in the uploaded project to answer this question."
            logger.info("Falling back to a context-based response because the LLM request failed.")
            
        # 6. Save conversational turn to history memory
        self.memory.add_turn(project_id, question, answer)
        
        logger.info("Chat Completed.")
        return ChatResponse(
            status="success",
            answer=answer,
            sources=sources,
            retrieved_chunks=len(retrieved_chunks),
            confidence=confidence
        )
