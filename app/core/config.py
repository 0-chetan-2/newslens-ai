"""
Global application configuration.

All project-wide constants should live here.
Avoid hardcoding values throughout the project.
"""

from pathlib import Path


class Settings:
    """Application settings."""

    # ------------------------------------------------------------------
    # Project
    # ------------------------------------------------------------------

    PROJECT_NAME = "NewsLens AI"

    VERSION = "1.0.0"

    DEBUG = True

    # ------------------------------------------------------------------
    # Database
    # ------------------------------------------------------------------

    DATABASE_NAME = "newslens_ai"

    DATABASE_URL = (
        "postgresql+psycopg://postgres:chetan2005@localhost:5432/newslens_ai"
    )

    # ------------------------------------------------------------------
    # Network
    # ------------------------------------------------------------------

    REQUEST_TIMEOUT = 30

    MAX_RETRIES = 3
    
    EVENT_SIMILARITY_THRESHOLD = 0.72
    
    EVENT_LOOKUP_LIMIT = 100

    USER_AGENT = (
        "NewsLensAI/1.0 "
        "(Research Project)"
    )

    # ------------------------------------------------------------------
    # Collection
    # ------------------------------------------------------------------

    MAX_ARTICLES_PER_SOURCE = 100

    SKIP_EMPTY_ARTICLES = True

    REMOVE_DUPLICATES = True

    CLEAN_TEXT = True

    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------

    LOG_LEVEL = "INFO"

    LOG_DIRECTORY = Path("logs")

    # ------------------------------------------------------------------
    # Project Directories
    # ------------------------------------------------------------------

    BASE_DIR = Path(__file__).resolve().parent.parent

    DATA_DIR = BASE_DIR / "data"

    CACHE_DIR = BASE_DIR / "cache"

    EXPORT_DIR = BASE_DIR / "exports"