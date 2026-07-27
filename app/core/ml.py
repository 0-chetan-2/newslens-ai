"""
Global ML models.

Models are loaded once and reused
throughout the application.
"""
from app.ml.embedding import EmbeddingGenerator
from app.ml.ner import NamedEntityExtractor
from app.ml.keyword_extractor import KeywordExtractor

embedding_model = EmbeddingGenerator()

ner_model = NamedEntityExtractor()

keyword_model = KeywordExtractor()