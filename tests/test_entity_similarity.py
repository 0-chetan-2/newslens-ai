from app.ml.entity_similarity import EntitySimilarity

entities1 = {
    "PERSON": [
        "Narendra Modi",
        "Elon Musk",
    ],
    "ORG": [
        "Tesla",
    ],
    "GPE": [
        "New Delhi",
    ],
}

entities2 = {
    "PERSON": [
        "Narendra Modi",
    ],
    "ORG": [
        "Tesla",
    ],
    "GPE": [
        "Delhi",
    ],
}

score = EntitySimilarity.jaccard_similarity(
    entities1,
    entities2,
)

print(score)