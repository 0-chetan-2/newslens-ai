"""
Similarity utilities.
"""

from sentence_transformers import util


class SimilarityEngine:
    """
    Computes similarity between embeddings.
    """

    @staticmethod
    def cosine_similarity(
        embedding1: list[float],
        embedding2: list[float],
    ) -> float:

        score = util.cos_sim(
            embedding1,
            embedding2,
        )

        return float(score.item())