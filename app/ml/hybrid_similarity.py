"""
Hybrid Similarity Engine

Combines multiple similarity metrics into one score.
"""

from app.ml.similarity import SimilarityEngine
from app.ml.entity_similarity import EntitySimilarity


class HybridSimilarity:
    """
    Combines embedding, entity and keyword similarity.
    """

    # Weights (must sum to 1.0)
    EMBEDDING_WEIGHT = 0.60
    ENTITY_WEIGHT = 0.25
    KEYWORD_WEIGHT = 0.15

    # ---------------------------------------------------------

    @staticmethod
    def keyword_similarity(
        keywords1: list[str],
        keywords2: list[str],
    ) -> float:
        """
        Compute Jaccard similarity between keyword lists.
        """

        set1 = set(word.lower() for word in keywords1)
        set2 = set(word.lower() for word in keywords2)

        if not set1 and not set2:
            return 0.0

        intersection = set1 & set2
        union = set1 | set2

        return len(intersection) / len(union)

    # ---------------------------------------------------------

    @classmethod
    def score(
        cls,
        embedding1: list[float],
        embedding2: list[float],
        entities1: dict[str, list[str]],
        entities2: dict[str, list[str]],
        keywords1: list[str],
        keywords2: list[str],
    ) -> tuple[float, dict]:
        """
        Calculate the final hybrid similarity score.
        """

        embedding_score = SimilarityEngine.cosine_similarity(
            embedding1,
            embedding2,
        )

        entity_score = EntitySimilarity.jaccard_similarity(
            entities1,
            entities2,
        )

        keyword_score = cls.keyword_similarity(
            keywords1,
            keywords2,
        )

        final_score = (
            embedding_score * cls.EMBEDDING_WEIGHT
            + entity_score * cls.ENTITY_WEIGHT
            + keyword_score * cls.KEYWORD_WEIGHT
        )

        return final_score, {
            "embedding": embedding_score,
            "entities": entity_score,
            "keywords": keyword_score,
        }