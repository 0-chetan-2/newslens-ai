from app.sources.rss_connector import RSSConnector


class TheHinduConnector(RSSConnector):

    SOURCE_NAME = "The Hindu"

    SOURCE_URL = "https://www.thehindu.com"

    RSS_URL = "https://www.thehindu.com/feeder/default.rss"

    COUNTRY = "India"

    CATEGORY = "National"