"""
Universal Article Extractor

Downloads a news article, extracts metadata using BeautifulSoup
and article content using Trafilatura.

This extractor is designed to work with multiple news websites.
"""

from typing import Dict
import requests
import trafilatura

from bs4 import BeautifulSoup

from app.core import Settings, logger


class ArticleExtractor:
    """
    Universal article extractor.
    """

    @staticmethod
    def extract(url: str) -> Dict:

        logger.info(f"Extracting article: {url}")

        html = ArticleExtractor._download(url)

        if not html:
            return ArticleExtractor._empty_result()

        metadata = ArticleExtractor._extract_metadata(html)

        text = ArticleExtractor._extract_text(html)

        return {
            "title": metadata["title"],
            "author": metadata["author"],
            "date": metadata["published"],
            "description": metadata["description"],
            "text": text,
        }

    # ---------------------------------------------------------

    @staticmethod
    def _download(url: str) -> str:
        """
        Download webpage.
        """

        headers = {
            "User-Agent": Settings.USER_AGENT
        }

        for attempt in range(Settings.MAX_RETRIES):

            try:

                response = requests.get(
                    url,
                    headers=headers,
                    timeout=Settings.REQUEST_TIMEOUT,
                )

                response.raise_for_status()

                return response.text

            except Exception as e:

                logger.warning(
                    f"Download failed ({attempt+1}/{Settings.MAX_RETRIES})"
                )

                if attempt == Settings.MAX_RETRIES - 1:
                    logger.exception(e)

        return ""

    # ---------------------------------------------------------

    @staticmethod
    def _extract_metadata(html: str) -> Dict:
        """
        Extract metadata using BeautifulSoup.
        """

        soup = BeautifulSoup(html, "html.parser")

        def get_meta(property_name=None, name=None):

            if property_name:

                tag = soup.find(
                    "meta",
                    property=property_name,
                )

                if tag:
                    return tag.get("content")

            if name:

                tag = soup.find(
                    "meta",
                    attrs={"name": name},
                )

                if tag:
                    return tag.get("content")

            return None

        title = (
            get_meta(property_name="og:title")
            or get_meta(name="twitter:title")
            or ""
        )

        author = (
            get_meta(property_name="article:author")
            or get_meta(name="author")
            or get_meta(name="twitter:creator")
            or None
        )

        published = (
            get_meta(property_name="article:published_time")
            or get_meta(property_name="article:modified_time")
            or None
        )

        description = (
            get_meta(property_name="og:description")
            or get_meta(name="description")
            or ""
        )

        return {
            "title": title.strip(),
            "author": author,
            "published": published,
            "description": description.strip(),
        }

    # ---------------------------------------------------------

    @staticmethod
    def _extract_text(html: str) -> str:
        """
        Extract article body.
        """

        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_images=False,
            include_links=False,
            include_tables=False,
            favor_precision=True,
        )

        if extracted is None:

            logger.warning("Trafilatura extraction failed.")

            return ""

        return extracted.strip()

    # ---------------------------------------------------------

    @staticmethod
    def _empty_result():

        return {
            "title": "",
            "author": None,
            "published": None,
            "description": "",
            "text": "",
        }