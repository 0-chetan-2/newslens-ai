"""
Main API Router

Combines all route modules.
"""

from fastapi import APIRouter

from app.api.routes.article import router as article_router
from app.api.routes.source import router as source_router
from app.api.routes.search import router as search_router

api_router = APIRouter()

# ---------------------------------------------------------
# Register Route Groups
# ---------------------------------------------------------

api_router.include_router(
    article_router,
    prefix="/articles",
    tags=["Articles"],
)

api_router.include_router(
    source_router,
    prefix="/sources",
    tags=["Sources"],
)

api_router.include_router(
    search_router,
    prefix="/search",
    tags=["Search"],
)