from typing import List

import feedparser

from app.core import logger
from app.extractor.article_extractor import ArticleExtractor
from app.schema.article import Article, ArticlePreview
from app.sources.base import BaseNewsConnector


class RSSConnector(BaseNewsConnector):
    """
    Generic RSS-based news connector.

    Any news source exposing an RSS feed can inherit
    from this class without reimplementing the logic.
    """

    def __init__(self):
        self.feed_url = self.RSS_URL

    # ---------------------------------------------------------

    def get_latest_articles(self) -> List[ArticlePreview]:
        """
        Fetch latest articles from RSS.
        """

        logger.info(
            f"Fetching RSS feed from {self.SOURCE_NAME}"
        )

        feed = feedparser.parse(self.feed_url)

        if feed.bozo:

            logger.warning(
                f"{self.SOURCE_NAME} RSS Warning: "
                f"{feed.bozo_exception}"
            )

        if not feed.entries:

            logger.warning(
                f"No articles found in "
                f"{self.SOURCE_NAME}"
            )

            return []

        logger.info(
            f"{self.SOURCE_NAME}: "
            f"Found {len(feed.entries)} RSS articles."
        )

        return [
            ArticlePreview(
                title=entry.get("title", "").strip(),
                url=entry.get("link", "").strip(),
                published=entry.get("published", ""),
                summary=entry.get("summary", "").strip(),
                source=self.SOURCE_NAME,
            )
            for entry in feed.entries
        ]

    # ---------------------------------------------------------

    def search_articles(
        self,
        query: str,
    ) -> List[ArticlePreview]:

        query = query.lower().strip()

        return [
            article
            for article in self.get_latest_articles()
            if query in article.title.lower()
            or query in article.summary.lower()
        ]

    # ---------------------------------------------------------

    def fetch_article(
        self,
        url: str,
    ) -> Article:
        """
        Download and extract article.
        """

        try:

            data = ArticleExtractor.extract(url)

            return Article(
                title=data["title"],
                url=url,
                author=data["author"],
                published=data["date"],
                description=data["description"],
                source=self.SOURCE_NAME,
                content=data["text"],
            )

        except Exception:

            logger.exception(
                f"Failed extracting {url}"
            )

            return Article(
                title="",
                url=url,
                author=None,
                published=None,
                description="",
                source=self.SOURCE_NAME,
                content="",
            )