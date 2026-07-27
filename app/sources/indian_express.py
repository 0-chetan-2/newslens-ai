from app.sources.rss_connector import RSSConnector


class IndianExpressConnector(RSSConnector):

    SOURCE_NAME = "Indian Express"

    SOURCE_URL = "https://indianexpress.com"

    RSS_URL = "https://indianexpress.com/section/india/feed/"

    COUNTRY = "India"

    CATEGORY = "National"