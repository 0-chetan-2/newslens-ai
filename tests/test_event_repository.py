from app.database.session import SessionLocal
from app.repositories.event_repository import EventRepository

db = SessionLocal()

repo = EventRepository(db)

events = repo.get_all_events()

# Find the first event that actually has articles
for event in events:

    count = repo.article_count(event.id)

    if count >1:

        print(f"Event ID : {event.id}")
        print(f"Title    : {event.title}")
        print(f"Articles : {count}")

        for article in repo.get_articles(event.id):
            print(f"- {article.source.name}")
            print(f"  {article.title}")

        break

db.close()