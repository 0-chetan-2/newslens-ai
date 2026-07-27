from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.repositories.article_repository import ArticleRepository

router = APIRouter()


@router.get("/")
def search_articles(
    q: str = Query(..., min_length=2),
    db: Session = Depends(get_db),
):
    """
    Search articles.
    """

    repo = ArticleRepository(db)

    return repo.search(q)