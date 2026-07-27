from app.ml.ner import NamedEntityExtractor

extractor = NamedEntityExtractor()

text = """
Prime Minister Narendra Modi met Elon Musk in New Delhi.

Tesla announced new AI investments in India.

Google and Microsoft also attended the meeting.
"""

entities = extractor.extract(text)

for label, values in entities.items():

    print(f"\n{label}")

    for value in values:

        print(f"  - {value}")