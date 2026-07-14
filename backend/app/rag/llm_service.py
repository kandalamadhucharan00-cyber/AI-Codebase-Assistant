from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings
from app.core.logging_config import logger

class LLMService:
    """
    Singleton service initializing ChatGoogleGenerativeAI model for reuse.
    Never reloads the model across HTTP requests.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(LLMService, cls).__new__(cls, *args, **kwargs)
            cls._instance._llm = None
        return cls._instance

    @property
    def llm(self) -> ChatGoogleGenerativeAI:
        if self._llm is None:
            logger.info("Initializing ChatGoogleGenerativeAI model 'gemini-3.5-flash'...")
            api_key = settings.GEMINI_API_KEY
            if not api_key:
                logger.error("GEMINI_API_KEY is not defined in the environment!")
                raise ValueError("GEMINI_API_KEY environment variable is missing.")

            try:
                self._llm = ChatGoogleGenerativeAI(
                    model="gemini-3.5-flash",
                    google_api_key=api_key,
                    temperature=0.0,
                    timeout=15,
                    max_retries=1,
                )
                logger.info("Google Gemini model initialized successfully.")
            except Exception as exc:
                logger.warning("Gemini client initialization failed; falling back to local-only behavior: %s", exc)
                raise ValueError("Gemini client unavailable") from exc
        return self._llm
