from app.sources.registry import SourceRegistry
from app.utils.json_exporter import JsonExporter


registry = SourceRegistry()

connector = registry.get_source("the_hindu")

preview = connector.get_latest_articles()[0]

article = connector.fetch_article(preview.url)

filepath = JsonExporter.export(
    "full_article.json",
    article.model_dump()
)

print(f"Saved to: {filepath}")