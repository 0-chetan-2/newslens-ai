from app.ml.embedding import EmbeddingGenerator
from app.ml.similarity import SimilarityEngine


def main():

    generator = EmbeddingGenerator()

    article1 = """
        The Government of India today launched a new national AI mission to accelerate artificial intelligence research,
        support startups and improve digital infrastructure across the country.
        """

    article2 = """
India announced a nationwide artificial intelligence initiative that will fund AI startups,
strengthen research laboratories and modernize digital infrastructure.
"""

    article3 = """
Manchester United defeated Liverpool 3-1 in the Premier League after scoring two goals in the second half.
"""

    e1 = generator.encode(article1)
    e2 = generator.encode(article2)
    e3 = generator.encode(article3)

    print(
        "AI vs AI:",
        SimilarityEngine.cosine_similarity(e1, e2),
    )

    print(
        "AI vs Football:",
        SimilarityEngine.cosine_similarity(e1, e3),
    )


if __name__ == "__main__":
    main()