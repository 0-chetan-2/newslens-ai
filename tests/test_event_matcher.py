from app.database.session import SessionLocal
from app.repositories.event_repository import EventRepository
from app.ml.embedding import EmbeddingGenerator
from app.ml.event_matcher import EventMatcher


db = SessionLocal()

repo = EventRepository(db)

generator = EmbeddingGenerator()

event = repo.create_event(
    title="India launches AI Mission",
    summary="National AI initiative",
)

event.embedding = generator.encode(
    event.title + " " + event.summary
)

db.commit()

matcher = EventMatcher(repo)

article = """
Government launches nationwide AI mission
to boost artificial intelligence startups.
"""

result, score = matcher.find_best_event(article)

print(result)

print(score)

db.close()