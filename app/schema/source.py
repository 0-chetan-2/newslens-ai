from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SourceResponse(BaseModel):
    """
    API response model for news sources.
    """

    id: int
    name: str
    website: str
    rss_url: str
    country: str
    category: str
    status: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )