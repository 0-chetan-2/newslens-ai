from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.database.models.article import Article
from app.repositories.base_repository import BaseRepository


class ArticleRepository(BaseRepository[Article]):
    """
    Repository for Article-specific database operations.
    """

    def __init__(self, db: Session):
        super().__init__(db, Article)

    # ---------------------------------------------------------

    def get_by_url(self, url: str) -> Article | None:
        """
        Retrieve an article by URL.
        """

        return (
            self.db.query(Article)
            .filter(Article.url == url)
            .first()
        )

    # ---------------------------------------------------------

    def exists(self, url: str) -> bool:
        """
        Check whether an article already exists.
        """

        return self.get_by_url(url) is not None

    # ---------------------------------------------------------

    def get_all(self) -> list[Article]:
        """
        Retrieve all articles ordered by publication date.
        """

        return (
            self.db.query(Article)
            .order_by(Article.published_at.desc())
            .all()
        )

    # ---------------------------------------------------------

    def get_all_urls(self) -> set[str]:
        """
        Return all stored article URLs.
        """

        rows = (
            self.db.query(Article.url)
            .all()
        )

        return {
            row[0]
            for row in rows
        }

    # ---------------------------------------------------------

    def search(self, keyword: str) -> list[Article]:
        """
        Search articles using title, summary or content.
        """

        keyword = f"%{keyword}%"

        return (
            self.db.query(Article)
            .filter(
                or_(
                    Article.title.ilike(keyword),
                    Article.summary.ilike(keyword),
                    Article.content.ilike(keyword),
                )
            )
            .order_by(Article.published_at.desc())
            .all()
        )