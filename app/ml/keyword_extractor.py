"""
Keyword Extractor

Extracts important keywords from news articles.
"""

import spacy

from app.core import logger


class KeywordExtractor:
    """
    Extract keywords from text using spaCy.
    """

    MODEL_NAME = "en_core_web_sm"

    def __init__(self):

        logger.info(
            f"Loading keyword model: {self.MODEL_NAME}"
        )

        self.nlp = spacy.load(self.MODEL_NAME)

        logger.info(
            "Keyword model loaded successfully."
        )

    # ---------------------------------------------------------

    def extract(
        self,
        text: str,
        top_k: int = 20,
    ) -> list[str]:
        """
        Extract keywords.
        """

        doc = self.nlp(text)

        keywords = []

        for token in doc:

            if (
                token.is_stop
                or token.is_punct
                or token.like_num
            ):
                continue

            if token.pos_ not in (
                "NOUN",
                "PROPN",
                "ADJ",
            ):
                continue

            word = token.lemma_.lower()

            if len(word) < 3:
                continue

            if word not in keywords:
                keywords.append(word)

        return keywords[:top_k]