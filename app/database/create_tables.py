from app.database.base import Base
from app.database.session import engine

from app.database.models.article import Article
from app.database.models.source import Source
from app.database.models.event import Event
print("Creating database tables...")

Base.metadata.create_all(bind=engine)



print("Done!")