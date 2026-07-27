import json
from pathlib import Path
from typing import Any


class JsonExporter:
    """
    Utility class for exporting project data to JSON files.
    """

    OUTPUT_DIR = Path("output")

    @classmethod
    def export(cls, filename: str, data: Any) -> Path:
        """
        Export any JSON-serializable object to the output folder.
        """

        cls.OUTPUT_DIR.mkdir(exist_ok=True)

        filepath = cls.OUTPUT_DIR / filename

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )

        return filepath