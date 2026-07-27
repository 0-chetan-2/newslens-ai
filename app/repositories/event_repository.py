from sqlalchemy.orm import Session

from app.database.models.article import Article
from app.database.models.event import Event
from app.repositories.base_repository import BaseRepository


class EventRepository(BaseRepository[Event]):
    """
    Repository for Event database operations.
    """

    def __init__(self, db: Session):
        super().__init__(db, Event)

    # ---------------------------------------------------------
    # Retrieval Methods
    # ---------------------------------------------------------

    def get_by_title(
        self,
        title: str,
    ) -> Event | None:
        """
        Retrieve an event by title.
        """

        return (
            self.db.query(Event)
            .filter(Event.title == title)
            .first()
        )

    # ---------------------------------------------------------

    def get_recent_events(
        self,
        limit: int = 100,
    ) -> list[Event]:
        """
        Return the most recent events.
        """

        return (
            self.db.query(Event)
            .order_by(Event.created_at.desc())
            .limit(limit)
            .all()
        )

    # ---------------------------------------------------------

    def get_all_events(self) -> list[Event]:
        """
        Return all events ordered by newest first.
        """

        return (
            self.db.query(Event)
            .order_by(Event.created_at.desc())
            .all()
        )

    # ---------------------------------------------------------

    def get_event(
        self,
        event_id: int,
    ) -> Event | None:
        """
        Retrieve an event by ID.
        """

        return self.get_by_id(event_id)

    # ---------------------------------------------------------

    def get_articles(
        self,
        event_id: int,
    ) -> list[Article]:
        """
        Return all articles belonging to an event.
        """

        event = self.get_by_id(event_id)

        if event is None:
            return []

        return event.articles

    # ---------------------------------------------------------

    def article_count(
        self,
        event_id: int,
    ) -> int:
        """
        Return the number of articles linked to an event.
        """

        event = self.get_by_id(event_id)

        if event is None:
            return 0

        return len(event.articles)

    # ---------------------------------------------------------
    # Creation Methods
    # ---------------------------------------------------------

    def create_event(
        self,
        title: str,
        summary: str | None = None,
    ) -> Event:
        """
        Create a new event.
        """

        event = Event(
            title=title,
            summary=summary,
        )

        return super().create(event)

    # ---------------------------------------------------------
    # Update Methods
    # ---------------------------------------------------------

    def update(
        self,
        event: Event,
    ) -> Event:
        """
        Persist changes made to an existing event.
        """

        self.db.commit()

        self.db.refresh(event)

        return event

    # ---------------------------------------------------------
    # Relationship Methods
    # ---------------------------------------------------------

    def assign_article(
        self,
        article: Article,
        event: Event,
    ) -> Article:
        """
        Assign an article to an event.
        """

        article.event_id = event.id

        self.db.commit()

        self.db.refresh(article)

        return article