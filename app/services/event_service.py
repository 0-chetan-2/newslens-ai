"""
Event Service

Responsible for assigning articles to events.
"""

from app.core import Settings, logger
from app.core.ml import (
    embedding_model,
    ner_model,
)

from app.ml.keyword_extractor import KeywordExtractor
from app.ml.hybrid_similarity import HybridSimilarity
from app.repositories.event_repository import EventRepository


class EventService:
    """
    Handles automatic event matching and creation.
    """

    def __init__(
        self,
        event_repo: EventRepository,
    ):
        self.event_repo = event_repo
        self.keyword_extractor = KeywordExtractor()

    # ---------------------------------------------------------------
    # Public API
    # ---------------------------------------------------------------

    def find_or_create_event(self, article):
        """
        Find the best matching event for an article.

        If no suitable event exists, create a new one.

        Args:
            article: Article object containing title, summary and content.

        Returns:
            Event object.
        """

        article_text = self._prepare_article_text(article)

        embedding, entities, keywords = self._extract_features(
            article_text
        )

        best_event, best_score = self._find_best_event(
            embedding,
            entities,
            keywords,
        )

        if best_event is None:

            logger.info(
                "No existing events found. Creating first event."
            )

            return self._create_event(
                article,
                embedding,
                entities,
                keywords,
            )

        logger.info(
            f"Best Match: {best_event.title} "
            f"(score={best_score:.4f})"
        )

        threshold = Settings.EVENT_SIMILARITY_THRESHOLD

        if best_score >= threshold:

            logger.info(
                f"Matched existing event "
                f"(threshold={Settings.EVENT_SIMILARITY_THRESHOLD:.2f})"
            )

            return best_event

        logger.info(
            f"Best score ({best_score:.4f}) is below threshold "
            f"({Settings.EVENT_SIMILARITY_THRESHOLD:.2f})."
        )

        logger.info("Creating a new event.")

        return self._create_event(
            article,
            embedding,
            entities,
            keywords,
        )

    # ---------------------------------------------------------------
    # Helpers
    # ---------------------------------------------------------------

    def _prepare_article_text(self, article) -> str:
        """
        Combine article title, summary and content into one string.
        """

        parts = [
            article.title or "",
            article.summary or "",
            article.content or "",
        ]

        article_text = "\n\n".join(
            part.strip()
            for part in parts
            if part and part.strip()
        )

        if not article_text:
            raise ValueError(
                "Article contains no usable text."
            )

        return article_text

    def _extract_features(self, article_text: str) -> tuple[list[float], dict, list[str]]:
        """
        Generate all AI features required for event matching.
        """

        embedding = embedding_model.encode(article_text)

        entities = ner_model.extract(article_text)

        keywords = self.keyword_extractor.extract(article_text)

        logger.info(
            f"Generated embedding ({len(embedding)} dimensions)"
        )

        return embedding, entities, keywords

    def _find_best_event(
        self,
        embedding,
        entities,
        keywords,
    ):
        """
        Find the best matching event among recent events.
        """

        events = self.event_repo.get_recent_events(
            Settings.EVENT_LOOKUP_LIMIT
        )
        logger.info(
            f"Loaded {len(events)} existing events."
        )

        logger.info("-" * 70)
        logger.info("Similarity Scores")
        logger.info("-" * 70)

        best_event = None
        best_score = float("-inf")

        for event in events:

            if event.embedding is None:
                continue

            score, details = HybridSimilarity.score(
                embedding,
                event.embedding,
                entities,
                event.entities or {},
                keywords,
                event.keywords or [],
            )

            logger.info(
                f"{event.title[:45]:45} "
                f"| Final={score:.3f} "
                f"| Emb={details['embedding']:.3f} "
                f"| Ent={details['entities']:.3f} "
                f"| Key={details['keywords']:.3f}"
            )

            if score > best_score:

                best_score = score
                best_event = event

        logger.info("-" * 70)

        return best_event, best_score

    def _create_event(
        self,
        article,
        embedding,
        entities,
        keywords,
    ):
        """
        Create and initialize a new event.
        """

        event = self.event_repo.create_event(
            title=article.title,
            summary=article.summary or "",
        )

        event.embedding = embedding
        event.entities = entities
        event.keywords = keywords

        self.event_repo.update(event)

        logger.info(
            f"Created Event #{event.id}"
        )

        return event

    def _update_event_features(
        self,
        event,
        article,
    ):
        """
        Future work

        - Merge keywords
        - Merge named entities
        - Update representative summary
        - Refresh embedding
        - Increase article count
        - Update last_updated timestamp
        """

        pass