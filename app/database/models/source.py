from datetime import datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Source(Base):
    """
    Database model representing a news source.
    """

    __tablename__ = "sources"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    website: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    rss_url: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    country: Mapped[str] = mapped_column(
        String(100),
        default="India",
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="active",
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )
    category: Mapped[str] = mapped_column(
        String(50),
        default="National",
        nullable=False,
    )

    # Relationship with Article model
    articles = relationship(
    "Article",
    back_populates="source",
    cascade="all, delete-orphan",
)

    def __repr__(self) -> str:
        return (
            f"<Source(id={self.id}, "
            f"name='{self.name}', "
            f"country='{self.country}')>"
        )