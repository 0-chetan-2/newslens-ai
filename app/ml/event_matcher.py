from app.ml.embedding import EmbeddingGenerator
from app.ml.similarity import SimilarityEngine
from app.repositories.event_repository import EventRepository
from app.core import Settings


class EventMatcher:

    def __init__(self, repo):

        self.repo = repo

        self.embedding = EmbeddingGenerator()

    def find_best_event(self, article_text):

        vector = self.embedding.encode(article_text)

        best_event = None

        best_score = -1

        events = self.repo.get_recent_events()

        for event in events:

            if event.embedding is None:
                continue

            score = SimilarityEngine.cosine_similarity(
                vector,
                event.embedding,
            )

            if score > best_score:

                best_score = score

                best_event = event

        if score >= Settings.EVENT_SIMILARITY_THRESHOLD:

            return best_event, best_score

        return None, best_score