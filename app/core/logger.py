"""
Centralized logging configuration for NewsLens AI.

Every module should import logger from here instead of
using print() statements.
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.core.config import Settings


# ------------------------------------------------------------------
# Create log directory
# ------------------------------------------------------------------

Settings.LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

LOG_FILE = Settings.LOG_DIRECTORY / "newslens.log"


# ------------------------------------------------------------------
# Logger
# ------------------------------------------------------------------

logger = logging.getLogger("NewsLensAI")
logger.setLevel(Settings.LOG_LEVEL)

# Prevent duplicate logs
logger.propagate = False


# ------------------------------------------------------------------
# Formatter
# ------------------------------------------------------------------

formatter = logging.Formatter(
    fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


# ------------------------------------------------------------------
# Console Handler
# ------------------------------------------------------------------

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

logger.addHandler(console_handler)


# ------------------------------------------------------------------
# File Handler
# ------------------------------------------------------------------

file_handler = RotatingFileHandler(
    filename=LOG_FILE,
    maxBytes=5 * 1024 * 1024,
    backupCount=5,
    encoding="utf-8",
)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)