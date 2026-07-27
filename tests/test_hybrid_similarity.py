from app.ml.hybrid_similarity import HybridSimilarity

embedding1 = [0.1, 0.2, 0.3]
embedding2 = [0.1, 0.2, 0.3]

entities1 = {
    "PERSON": ["Narendra Modi"],
    "ORG": ["Tesla"],
}

entities2 = {
    "PERSON": ["Narendra Modi"],
    "ORG": ["Tesla"],
}

keywords1 = [
    "india",
    "ai",
    "tesla",
]

keywords2 = [
    "india",
    "ai",
    "tesla",
]

score, details = HybridSimilarity.score(
    embedding1,
    embedding2,
    entities1,
    entities2,
    keywords1,
    keywords2,
)

print(f"Final Score : {score:.4f}")
print(details)