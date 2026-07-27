import feedparser

RSS = "https://indianexpress.com/section/india/feed/"

feed = feedparser.parse(RSS)

print(len(feed.entries))

for article in feed.entries[:5]:
    print(article.title)
    print(article.link)
    print()