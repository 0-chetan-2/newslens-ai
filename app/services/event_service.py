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

    def __init__(self, event_repo):

        self.event_repo = event_repo

        self.keyword_extractor = KeywordExtractor()

    def find_or_create_event(self, article):
        """
        Find the best matching event for an article.

        If no suitable event exists, create a new one.

        Args:
            article: Article object containing title, summary and content.

        Returns:
            Event object.
        """

        # ---------------------------------------------------------
        # Build text for embedding generation
        # ---------------------------------------------------------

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

        # ---------------------------------------------------------
        # Generate embedding
        # ---------------------------------------------------------

        article_embedding = embedding_model.encode(article_text)
        
        article_entities = ner_model.extract(
            article_text
        )

        article_keywords = self.keyword_extractor.extract(
            article_text
        )

        logger.info(
            f"Generated embedding ({len(article_embedding)} dimensions)"
        )

        # ---------------------------------------------------------
        # Load recent events
        # ---------------------------------------------------------

        events = self.event_repo.get_recent_events()

        logger.info(
            f"Loaded {len(events)} existing events."
        )

        logger.info("-" * 70)
        logger.info("Similarity Scores")
        logger.info("-" * 70)

        best_event = None
        best_score = float("-inf")

        # ---------------------------------------------------------
        # Compare with every event
        # ---------------------------------------------------------

        for event in events:

            if event.embedding is None:
                continue

            score, details = HybridSimilarity.score(
                article_embedding,
                event.embedding,
                article_entities,
                event.entities or {},
                article_keywords,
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

        # ---------------------------------------------------------
        # No events in database
        # ---------------------------------------------------------

        if best_event is None:

            logger.info(
                "No existing events found. Creating first event."
            )

            new_event = self.event_repo.create_event(
                title=article.title,
                summary=article.summary or "",
            )

            new_event.embedding = article_embedding

            self.event_repo.update(new_event)

            logger.info(
                f"Created Event #{new_event.id}"
            )

            return new_event

        logger.info(
            f"Best Match: {best_event.title} "
            f"(score={best_score:.4f})"
        )

        # ---------------------------------------------------------
        # Existing event matched
        # ---------------------------------------------------------

        if best_score >= Settings.EVENT_SIMILARITY_THRESHOLD:

            logger.info(
                f"Matched existing event "
                f"(threshold={Settings.EVENT_SIMILARITY_THRESHOLD:.2f})"
            )

            return best_event

        # ---------------------------------------------------------
        # Create new event
        # ---------------------------------------------------------

        logger.info(
            f"Best score ({best_score:.4f}) is below threshold "
            f"({Settings.EVENT_SIMILARITY_THRESHOLD:.2f})."
        )

        logger.info("Creating a new event.")

        new_event = self.event_repo.create_event(
            title=article.title,
            summary=article.summary or "",
        )

        new_event.embedding = article_embedding

        new_event.entities = article_entities

        new_event.keywords = article_keywords

        self.event_repo.update(new_event)

        logger.info(
            f"Created Event #{new_event.id}"
        )

        return new_event