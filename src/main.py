"""
Main FastAPI application for AOKhmer API.

Khmer Language Learning Platform API
Version: 2.0.0
"""

import logging
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from src.api import auth, lyrics, songs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> Any:
    """Application lifespan manager.

    Handles startup and shutdown events for the FastAPI application.
    Initializes logging and graceful shutdown.
    """
    logger.info("🚀 Starting AOKhmer API...")
    logger.info("📖 API Documentation: /docs")
    logger.info("📋 ReDoc: /redoc")
    yield
    logger.info("👋 Shutting down AOKhmer API...")


app = FastAPI(
    title="AOKhmer API",
    description="Khmer Language Learning Platform API - Process and learn Khmer songs with AI-powered romanization, translation, and vocabulary extraction.",
    version="2.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(songs.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1")
app.include_router(lyrics.router, prefix="/api/v1")


@app.get("/", tags=["Root"])
async def root() -> dict[str, Any]:
    """Root endpoint - welcome message and API information."""
    return {
        "message": "Welcome to AOKhmer API",
        "version": "2.0.0",
        "description": "Khmer Language Learning Platform",
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health",
    }


@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    """Health check endpoint for monitoring."""
    return {"status": "healthy", "service": "aokhmer-api", "version": "2.0.0"}


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Global exception handler for unhandled errors."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "type": type(exc).__name__,
        },
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
