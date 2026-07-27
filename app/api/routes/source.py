from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.repositories.source_repository import SourceRepository
from app.schema.source import SourceResponse

router = APIRouter()


@router.get(
    "/",
    response_model=list[SourceResponse],
)
def get_sources(db: Session = Depends(get_db)):
    """
    Get all news sources.
    """

    repo = SourceRepository(db)

    return repo.get_all()


@router.get(
    "/active",
    response_model=list[SourceResponse],
)
def get_active_sources(db: Session = Depends(get_db)):
    """
    Get active news sources.
    """

    repo = SourceRepository(db)

    return repo.get_active_sources()