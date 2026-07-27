from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ArticleResponse(BaseModel):
    """
    API response model.
    """

    id: int
    source_id: int

    title: str

    author: str | None

    published_at: datetime | None

    summary: str | None

    content: str

    url: str

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )

class ArticlePreview(BaseModel):
    title: str
    url: str
    published: str
    summary: str
    source: str


class Article(BaseModel):
    title: str
    url: str
    author: str | None = None
    published: str | None = None
    description: str = ""
    summary: str | None = None
    source: str
    content: str