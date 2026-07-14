from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logging_config import setup_logging, logger
from app.api.health import router as health_router
from app.api.upload import router as upload_router
from app.api.scanner import router as scanner_router
from app.api.indexing import router as indexing_router
from app.api.chat import router as chat_router
from app.api.github_import import router as github_import_router
from app.api.code_review import router as code_review_router
from app.api.documentation import router as documentation_router
from app.api.test_generation import router as test_generation_router
from app.api.security_scan import router as security_scan_router
from app.api.repository_summary import router as repository_summary_router
from app.api.refactoring import router as refactoring_router
from app.api.explain_code import router as explain_code_router
from app.api.search import router as search_router

# Initialize logging configuration before building application
setup_logging()

# Initialize FastAPI App instance
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Backend APIs for AI Codebase Assistant",
    version="1.0.0",
)

# Enable CORS for frontend integrations
cors_origins = settings.CORS_ORIGINS if settings.CORS_ORIGINS else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Application Lifecycle Hook
@app.on_event("startup")
async def on_startup():
    logger.info(f"Starting {settings.PROJECT_NAME} in '{settings.ENV}' mode.")
    logger.info("Project configuration successfully loaded.")

# Include router namespaces
app.include_router(health_router)
app.include_router(upload_router)
app.include_router(scanner_router)
app.include_router(indexing_router)
app.include_router(chat_router)
app.include_router(github_import_router)
app.include_router(code_review_router)
app.include_router(documentation_router)
app.include_router(test_generation_router)
app.include_router(security_scan_router)
app.include_router(repository_summary_router)
app.include_router(refactoring_router)
app.include_router(explain_code_router)
app.include_router(search_router)
