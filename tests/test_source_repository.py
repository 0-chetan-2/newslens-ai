from app.database.session import SessionLocal
from app.repositories.source_repository import SourceRepository


def main():

    db = SessionLocal()

    repo = SourceRepository(db)

    source = repo.create(
        name="The Hindu",
        website="https://www.thehindu.com",
        rss_url="https://www.thehindu.com/feeder/default.rss",
    )

    print(source)

    print()

    print(repo.get_all())

    db.close()


if __name__ == "__main__":
    main()