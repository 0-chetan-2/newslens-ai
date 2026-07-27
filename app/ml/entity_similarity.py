"""
Entity Similarity

Compares two sets of named entities.
"""


class EntitySimilarity:
    """
    Computes similarity between extracted entities.
    """

    @staticmethod
    def jaccard_similarity(
        entities1: dict[str, list[str]],
        entities2: dict[str, list[str]],
    ) -> float:
        """
        Compute Jaccard similarity across all entities.
        """

        set1 = set()
        set2 = set()

        for values in entities1.values():
            set1.update(
                value.lower()
                for value in values
            )

        for values in entities2.values():
            set2.update(
                value.lower()
                for value in values
            )

        if not set1 and not set2:
            return 0.0

        intersection = set1.intersection(set2)
        union = set1.union(set2)

        return len(intersection) / len(union)