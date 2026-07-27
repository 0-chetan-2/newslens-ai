"""
Named Entity Recognition (NER)

Extracts important entities from news articles using spaCy.
"""

import spacy

from app.core import logger


class NamedEntityExtractor:
    """
    Extract named entities from news articles.
    """

    MODEL_NAME = "en_core_web_sm"

    def __init__(self):

        logger.info(
            f"Loading spaCy model: {self.MODEL_NAME}"
        )

        self.nlp = spacy.load(
            self.MODEL_NAME
        )

        logger.info(
            "spaCy model loaded successfully."
        )

    # ---------------------------------------------------------

    def extract(
        self,
        text: str,
    ) -> dict[str, list[str]]:
        """
        Extract named entities from text.

        Returns:
            Dictionary grouped by entity type.
        """

        doc = self.nlp(text)

        entities = {}

        for ent in doc.ents:

            label = ent.label_

            value = ent.text.strip()

            if not value:
                continue

            entities.setdefault(label, [])

            if value not in entities[label]:
                entities[label].append(value)

        return entities