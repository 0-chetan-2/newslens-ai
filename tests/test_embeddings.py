from app.ml.embedding import EmbeddingGenerator


def main():

    model = EmbeddingGenerator()

    text = (
        "India launches a national AI mission "
        "to accelerate artificial intelligence."
    )

    vector = model.encode(text)

    print(f"Embedding Dimension : {len(vector)}")

    print()

    print(vector[:10])


if __name__ == "__main__":
    main()