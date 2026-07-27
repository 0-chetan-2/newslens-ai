from app.sources.indian_express import IndianExpressConnector

connector = IndianExpressConnector()

preview = connector.get_latest_articles()[0]

print("RSS Title:")
print(preview.title)
print()

article = connector.fetch_article(preview.url)

print("Extracted Title:")
print(article.title)
print()

print("Author:")
print(article.author)
print()

print("Content Length:")
print(len(article.content))
print()

print(article.content[:500])