from app.sources.indian_express import IndianExpressConnector

connector = IndianExpressConnector()

articles = connector.get_latest_articles()

print(f"Articles Found: {len(articles)}")

for article in articles[:5]:
    print(article.title)