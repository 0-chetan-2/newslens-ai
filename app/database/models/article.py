from datetime import datetime
from sqlalchemy import ForeignKey,DateTime,Integer,String,Text
from sqlalchemy.orm import Mapped,relationship,mapped_column
from sqlalchemy import ForeignKey
from app.database.base import Base

class Article(Base):
    __tablename__="articles"

    id: Mapped[int]=mapped_column(
        Integer,primary_key=True,
        index=True,
        autoincrement=True
    )

    source_id:Mapped[int]=mapped_column(
        ForeignKey("sources.id"),
        nullable=True
    )
    title:Mapped[str]=mapped_column(
        String(500),
        nullable=False,
    )
    author:Mapped[str |None]=mapped_column(
        String(255),
        nullable=True,
    )
    published_at :Mapped[datetime|None]=mapped_column(
        DateTime,
        nullable=True,
    )
    summary:Mapped[str|None]=mapped_column(
        Text,
        nullable=True,
    )
    content:Mapped[str]=mapped_column(
         Text,
        nullable=False,
    )
    url:Mapped[str]=mapped_column(
        String(1000),
        unique=True,
        nullable=False,
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )
    event_id: Mapped[int | None] = mapped_column(
        ForeignKey("events.id"),
        nullable=True,
    )
    source = relationship(
        "Source",
        back_populates="articles",
    )
    event = relationship(
        "Event",
        back_populates="articles",
    )
    def __repr__(self) -> str:
        return (
            f"<Article(id={self.id}, "
            f"title='{self.title[:50]}...', "
            f"source_id={self.source_id})>"
        )


