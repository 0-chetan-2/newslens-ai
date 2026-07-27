from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.repositories.article_repository import ArticleRepository
from app.schema.article import ArticleResponse

router = APIRouter()


@router.get(
    "/",
    response_model=list[ArticleResponse],
)
def get_articles(db: Session = Depends(get_db)):
    """
    Get all articles.
    """

    repo = ArticleRepository(db)

    return repo.get_all()


@router.get(
    "/{article_id}",
    response_model=ArticleResponse,
)
def get_article(article_id: int, db: Session = Depends(get_db)):
    """
    Get article by ID.
    """

    repo = ArticleRepository(db)

    article = repo.get_by_id(article_id)

    if article is None:
        raise HTTPException(
            status_code=404,
            detail="Article not found",
        )

    return article