from app.collector.news_collector import NewsCollector


def main():

    collector = NewsCollector()

    stats = collector.collect("The Hindu")

    collector.close()

    print()

    print("=" * 40)

    print(stats)


if __name__ == "__main__":
    main()