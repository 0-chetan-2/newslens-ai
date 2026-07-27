"""
News Collector

Coordinates the complete news collection pipeline.

Pipeline:
RSS Feed
    ↓
Connector
    ↓
Article Extraction
    ↓
Text Cleaning
    ↓
Duplicate Detection
    ↓
Repository
    ↓
PostgreSQL
"""

from email.utils import parsedate_to_datetime
from time import perf_counter

from app.core import logger
from app.database.models.article import Article
from app.database.session import SessionLocal
from app.repositories.article_repository import ArticleRepository
from app.repositories.source_repository import SourceRepository
from app.sources.registry import SourceRegistry
from app.utils.text_cleaner import TextCleaner
from concurrent.futures import ThreadPoolExecutor, as_completed
from app.services.event_service import EventService
from app.repositories.event_repository import EventRepository


class NewsCollector:
    """
    Coordinates the complete news collection pipeline.
    """

    def __init__(self):

        self.registry = SourceRegistry()

        self.db = SessionLocal()

        self.source_repo = SourceRepository(self.db)
        self.article_repo = ArticleRepository(self.db)
        self.event_repo = EventRepository(self.db)

        self.event_service = EventService(
            self.event_repo
        )
    
    
    def _process_preview(self, connector, preview):
        """
        Download and process a single article.

        Returns:
            tuple(preview, article, cleaned_content)
            or None if processing fails.
        """

        try:
            article = connector.fetch_article(preview.url)

            if not article.content:
                return None

            content = TextCleaner.clean(article.content)

            if not TextCleaner.is_valid(content):
                return None

            return preview, article, content

        except Exception:
            logger.exception(
                f"Failed: {preview.url}"
            )
            return None

    def collect(self, source_name: str) -> dict:
        """
        Collect articles from a registered news source.

        Args:
            source_name: Registered source name.

        Returns:
            Collection statistics.
        """

        start_time = perf_counter()

        connector = self.registry.get_source(source_name)

        logger.info("=" * 70)
        logger.info(f"Collecting from {connector.SOURCE_NAME}")

        previews = connector.get_latest_articles()

        total = len(previews)

        logger.info(f"Found {total} RSS articles")

        source = self.source_repo.get_or_create(
            name=connector.SOURCE_NAME,
            website=connector.SOURCE_URL,
            rss_url=connector.RSS_URL,
            country=connector.COUNTRY,
            category=connector.CATEGORY,
        )

        saved = 0
        skipped = 0
        failed = 0

        existing_urls = self.article_repo.get_all_urls()

        logger.info(
            f"Loaded {len(existing_urls)} existing URLs."
        )

        for index, preview in enumerate(previews, start=1):

            try:

                # --------------------------------------------------
                # Validate URL
                # --------------------------------------------------

                if not preview.url:

                    skipped += 1

                    logger.warning(
                        "Skipping article with empty URL."
                    )

                    continue

                # --------------------------------------------------
                # Skip duplicate articles
                # --------------------------------------------------

                if preview.url in existing_urls:

                    skipped += 1

                    logger.warning(
                        f"Duplicate: {preview.title}"
                    )

                    continue

                # --------------------------------------------------
                # Fetch complete article
                # --------------------------------------------------

                article = connector.fetch_article(
                    preview.url
                )

                # --------------------------------------------------
                # Empty content
                # --------------------------------------------------

                if not article.content or not article.content.strip():

                    skipped += 1

                    logger.warning(
                        f"Empty article: {preview.title}"
                    )

                    continue

                # --------------------------------------------------
                # Clean article
                # --------------------------------------------------

                content = TextCleaner.clean(
                    article.content
                )

                if not TextCleaner.is_valid(content):

                    skipped += 1

                    logger.warning(
                        f"Article too short: {preview.title}"
                    )

                    continue

                # --------------------------------------------------
                # Title
                # --------------------------------------------------

                title = (
                    article.title.strip()
                    if article.title and article.title.strip()
                    else preview.title.strip()
                )
                
                if not title:
                    title="Untitled Article"
                
                
                # --------------------------------------------------
                # Find or create the corresponding event
                # --------------------------------------------------
                article.title = title
                article.content = content
                article.summary = preview.summary or ""


                event = self.event_service.find_or_create_event(
                    article
                )

                # --------------------------------------------------
                # Publication Date
                # --------------------------------------------------

                published = None

                try:

                    if article.published:

                        published = parsedate_to_datetime(
                            article.published
                        )

                    elif preview.published:

                        published = parsedate_to_datetime(
                            preview.published
                        )

                except Exception:

                    published = None

                # --------------------------------------------------
                # Database object
                # --------------------------------------------------

                db_article = Article(
                    event_id=event.id,
                    source_id=source.id,
                    title=title,
                    author=article.author,
                    published_at=published,
                    summary=preview.summary,
                    content=content,
                    url=preview.url,
                )

                self.article_repo.create(
                    db_article
                )

                existing_urls.add(
                    preview.url
                )

                saved += 1

                logger.info(
                    f"[{index}/{total}] "
                    f"Saved Article #{db_article.id} "
                    f"(Event #{event.id}) "
                    f"{title[:60]}"
                )

            except Exception:

                failed += 1

                logger.exception(
                    f"Failed to process article: {preview.url}"
                )

        elapsed = round(
            perf_counter() - start_time,
            2,
        )

        logger.info("=" * 70)
        logger.info("Collection Summary")
        logger.info("-" * 70)
        logger.info(f"Source   : {connector.SOURCE_NAME}")
        logger.info(f"Found    : {total}")
        logger.info(f"Saved    : {saved}")
        logger.info(f"Skipped  : {skipped}")
        logger.info(f"Failed   : {failed}")
        logger.info(f"Time     : {elapsed} seconds")
        logger.info("=" * 70)

        return {
            "source": connector.SOURCE_NAME,
            "found": total,
            "saved": saved,
            "skipped": skipped,
            "failed": failed,
            "time": elapsed,
        }

    def close(self):
        """
        Close the database session.
        """

        self.db.close()