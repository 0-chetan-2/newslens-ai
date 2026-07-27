from app.database.session import SessionLocal
from app.repositories.event_repository import EventRepository
from app.services.event_service import EventService


class DummyArticle:

    title = "India launches National AI Mission"

    summary = "Government announces AI initiative."

    content = """
    The Government of India has announced a new
    AI mission to strengthen research and innovation.
    """


def main():

    db = SessionLocal()

    repo = EventRepository(db)

    service = EventService(repo)

    events = service.find_or_create_event(
        DummyArticle()
    )

    print()

    print(f"Events Loaded: {len(events)}")

    db.close()


if __name__ == "__main__":
    main()