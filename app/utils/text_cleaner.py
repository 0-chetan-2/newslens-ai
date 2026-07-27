"""
Utility class for cleaning extracted news articles.

This module removes unwanted boilerplate text while preserving
the actual journalistic content.
"""

import re


class TextCleaner:

    @staticmethod
    def clean(text: str) -> str:
        """
        Clean extracted article text.

        Parameters
        ----------
        text : str
            Raw extracted article text.

        Returns
        -------
        str
            Cleaned article text.
        """

        if not text:
            return ""

        # -----------------------------------------
        # Normalize line endings
        # -----------------------------------------

        text = text.replace("\r\n", "\n")
        text = text.replace("\r", "\n")

        # -----------------------------------------
        # Remove excessive whitespace
        # -----------------------------------------

        text = re.sub(r"[ \t]+", " ", text)

        # -----------------------------------------
        # Remove repeated blank lines
        # -----------------------------------------

        text = re.sub(r"\n{3,}", "\n\n", text)

        # -----------------------------------------
        # Remove "Published - ..."
        # -----------------------------------------

        text = re.sub(
            r"Published\s*-\s*.*?\n",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Remove Updated date
        # -----------------------------------------

        text = re.sub(
            r"Updated\s*-\s*.*?\n",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Remove Read More
        # -----------------------------------------

        text = re.sub(
            r"Read\s+More.*",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Remove Advertisement
        # -----------------------------------------

        text = re.sub(
            r"Advertisement",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Remove Follow Us
        # -----------------------------------------

        text = re.sub(
            r"Follow\s+Us.*",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Remove Subscribe
        # -----------------------------------------

        text = re.sub(
            r"Subscribe\s+Now.*",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Remove Copyright
        # -----------------------------------------

        text = re.sub(
            r"Copyright.*",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # -----------------------------------------
        # Collapse multiple spaces
        # -----------------------------------------

        text = re.sub(r" {2,}", " ", text)

        # -----------------------------------------
        # Collapse multiple blank lines
        # -----------------------------------------

        text = re.sub(r"\n{2,}", "\n\n", text)

        return text.strip()

    @staticmethod
    def word_count(text: str) -> int:
        """
        Count words in cleaned text.
        """

        if not text:
            return 0

        return len(text.split())

    @staticmethod
    def is_valid(text: str, minimum_words: int = 100) -> bool:
        """
        Check whether an article contains enough content.
        """

        return TextCleaner.word_count(text) >= minimum_words