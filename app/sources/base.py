from abc import ABC, abstractmethod
from typing import ClassVar

from app.schema.article import Article, ArticlePreview


class BaseNewsConnector(ABC):

    SOURCE_NAME: ClassVar[str]
    SOURCE_URL: ClassVar[str]
    RSS_URL: ClassVar[str]
    COUNTRY: ClassVar[str]
    CATEGORY: ClassVar[str]

    @abstractmethod
    def get_latest_articles(self) -> list[ArticlePreview]:
        pass

    @abstractmethod
    def fetch_article(self, url: str) -> Article:
        pass