import requests
from bs4 import BeautifulSoup

from app.extractor.article_extractor import ArticleExtractor


URL = "https://www.thehindu.com/sci-tech/technology/physical-ai-is-now-mainstream-reveals-tcs-survey/article71253527.ece"


def print_meta(soup: BeautifulSoup, name=None, property=None):
    """
    Helper to print a meta tag and its content.
    """
    if name:
        tag = soup.find("meta", attrs={"name": name})
        print(f"\n{name}")
    else:
        tag = soup.find("meta", property=property)
        print(f"\n{property}")

    if tag:
        print("Tag      :", tag)
        print("Content  :", tag.get("content"))
    else:
        print("Not Found")


def main():

    print("=" * 80)
    print("STEP 1 : BeautifulSoup Metadata")
    print("=" * 80)

    response = requests.get(
        URL,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/138.0 Safari/537.36"
            )
        },
        timeout=30,
    )

    soup = BeautifulSoup(response.text, "html.parser")

    print_meta(soup, property="og:title")
    print_meta(soup, property="og:description")
    print_meta(soup, property="article:published_time")
    print_meta(soup, property="article:modified_time")
    print_meta(soup, property="article:author")

    print_meta(soup, name="author")
    print_meta(soup, name="twitter:title")
    print_meta(soup, name="twitter:description")
    print_meta(soup, name="twitter:creator")

    print("\n")

    print("=" * 80)
    print("STEP 2 : Search ALL author related meta tags")
    print("=" * 80)

    for tag in soup.find_all("meta"):

        name = tag.get("name", "").lower()
        prop = tag.get("property", "").lower()

        if (
            "author" in name
            or "author" in prop
            or "creator" in name
            or "creator" in prop
        ):
            print(tag)

    print("\n")

    print("=" * 80)
    print("STEP 3 : Search JSON-LD")
    print("=" * 80)

    scripts = soup.find_all("script", type="application/ld+json")

    print(f"Found {len(scripts)} JSON-LD blocks\n")

    for i, script in enumerate(scripts):

        print(f"\n------ JSON-LD {i+1} ------")

        text = script.string

        if text:
            print(text[:1200])

    print("\n")

    print("=" * 80)
    print("STEP 4 : Test ArticleExtractor")
    print("=" * 80)

    article = ArticleExtractor.extract(URL)

    print()

    print("Title:")
    print(article["title"])

    print()

    print("Author:")
    print(article["author"])

    print()

    print("Published:")
    print(article["date"])

    print()

    print("Content Preview:")
    print(article["text"][:600])

    print()

    print("Word Count:")
    print(len(article["text"].split()))

    print("=" * 80)


if __name__ == "__main__":
    main()