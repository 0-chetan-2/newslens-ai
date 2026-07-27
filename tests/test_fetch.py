from app.sources.the_hindu import TheHinduConnector

connector = TheHinduConnector()

articles = connector.get_latest_articles()

article = connector.fetch_article(articles[0].url)

print("=" * 80)
print(article.title)
print("=" * 80)
print()

print("Author:", article.author)
print("Published:", article.published)
print()

print(article.content[:1000])