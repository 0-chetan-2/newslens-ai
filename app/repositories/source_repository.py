from sqlalchemy.orm import Session

from app.database.models.source import Source
from app.repositories.base_repository import BaseRepository


class SourceRepository(BaseRepository[Source]):
    """
    Repository for Source-specific database operations.
    """

    def __init__(self, db: Session):
        super().__init__(db, Source)

    # ---------------------------------------------------------

    def get_by_name(self, name: str) -> Source | None:
        """
        Retrieve a news source by name.
        """

        return (
            self.db.query(Source)
            .filter(Source.name == name)
            .first()
        )

    def get_or_create(self,name: str,website: str,rss_url: str,country: str,category: str,) -> Source:
        """
        Return an existing source if it exists,
        otherwise create a new one.
        """

        source = (
            self.db.query(self.model)
            .filter(self.model.name == name)
            .first()
        )

        if source:
            return source

        source = self.model(
            name=name,
            website=website,
            rss_url=rss_url,
            country=country,
            category=category,
            status="active",
        )

        return super().create(source)
    # ---------------------------------------------------------

    def exists(self, name: str) -> bool:
        """
        Check whether a source already exists.
        """

        return self.get_by_name(name) is not None

    # ---------------------------------------------------------


    # ---------------------------------------------------------
    
    

    def get_active_sources(self) -> list[Source]:
        """
        Return all active news sources.
        """

        return (
            self.db.query(Source)
            .filter(Source.status == "active")
            .order_by(Source.name)
            .all()
        )

    # ---------------------------------------------------------

    def deactivate(self, source_id: int) -> bool:
        """
        Mark a source as inactive.
        """

        source = self.get_by_id(source_id)

        if source is None:
            return False

        source.status = "inactive"

        self.update(source)

        return True