from app.sources.registry import SourceRegistry


def main():

    registry = SourceRegistry()

    print("=" * 50)
    print("Registered Sources")
    print("=" * 50)

    for source in registry.list_sources():
        print(source)

    print()

    connector = registry.get_source("the_hindu")

    articles = connector.get_latest_articles()

    print(f"Retrieved {len(articles)} articles")

    print()

    first_article = articles[0]

    print("First Article")
    print("-" * 50)
    print("Title:", first_article.title)
    print("Source:", first_article.source)
    print("Published:", first_article.published)
    print("URL:", first_article.url)


if __name__ == "__main__":
    main()