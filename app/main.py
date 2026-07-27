"""
NewsLens AI

Main FastAPI application.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import api_router
from app.core import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup and shutdown events.
    """

    logger.info("=" * 70)
    logger.info("Starting NewsLens AI API...")
    logger.info("=" * 70)

    yield

    logger.info("=" * 70)
    logger.info("Shutting down NewsLens AI API...")
    logger.info("=" * 70)


app = FastAPI(
    title="NewsLens AI",
    description="AI-powered News Collection and Comparison Platform",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Register all API routes
app.include_router(api_router)


@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint.
    """

    return {
        "application": "NewsLens AI",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
async def health():
    """
    Health check endpoint.
    """

    return {
        "status": "healthy"
    }