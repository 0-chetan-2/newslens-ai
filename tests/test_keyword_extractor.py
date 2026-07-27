from app.ml.keyword_extractor import KeywordExtractor

extractor = KeywordExtractor()

text = """
Prime Minister Narendra Modi met Elon Musk
to discuss AI investments in India.

Tesla announced new semiconductor research
centres in Bengaluru.
"""

keywords = extractor.extract(text)

print(keywords)