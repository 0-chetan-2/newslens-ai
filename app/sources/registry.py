"""
Source Registry

Maintains all available news source connectors.

Every news source (The Hindu, Indian Express, etc.)
must be registered here before it can be used by
the NewsCollector.
"""

from typing import Dict

from app.core import logger
from app.sources.base import BaseNewsConnector
from app.sources.the_hindu import TheHinduConnector
from app.sources.indian_express import IndianExpressConnector


class SourceRegistry:
    """
    Registry for all news source connectors.
    """

    def __init__(self):
        """
        Initialize the registry and register all available
        news source connectors.
        """

        self._sources: Dict[str, BaseNewsConnector] = {}

        self._register_default_sources()

    # ==========================================================
    # Internal Methods
    # ==========================================================

    def _register_default_sources(self) -> None:
        """
        Register all built-in news connectors.
        """

        self.register(
            "the_hindu",
            TheHinduConnector(),
        )

        self.register(
            "indian_express",
            IndianExpressConnector(),
        )

        logger.info(
            f"Registered {len(self._sources)} news sources."
        )

    # ==========================================================
    # Public Methods
    # ==========================================================

    def register(
        self,
        name: str,
        connector: BaseNewsConnector,
    ) -> None:
        """
        Register a news source connector.

        Args:
            name:
                Unique identifier of the connector.

            connector:
                Connector instance.
        """

        name = (name.lower().strip().replace(" ", "_")
)

        if name in self._sources:
            logger.warning(
                f"Source '{name}' is already registered."
            )
            return

        self._sources[name] = connector

        logger.info(f"Registered source: {name}")

    def unregister(self, name: str) -> None:
        """
        Remove a registered connector.

        Args:
            name:
                Registered source name.
        """

        name = name.lower().strip()

        if name not in self._sources:

            logger.warning(
                f"Source '{name}' does not exist."
            )
            return

        del self._sources[name]

        logger.info(f"Removed source: {name}")

    def get_source(
        self,
        name: str,
    ) -> BaseNewsConnector:
        """
        Retrieve a connector.

        Args:
            name:
                Registered source name.

        Returns:
            BaseNewsConnector
        """

        name = (name.lower().strip().replace(" ", "_"))

        if name not in self._sources:

            raise ValueError(
                f"Source '{name}' is not registered."
            )

        return self._sources[name]

    def get_all_sources(
        self,
    ) -> Dict[str, BaseNewsConnector]:
        """
        Return all registered connectors.
        """

        return self._sources.copy()

    def list_sources(self) -> list[str]:
        """
        Return all registered source names.
        """

        return sorted(self._sources.keys())

    def has_source(
        self,
        name: str,
    ) -> bool:
        """
        Check whether a source exists.
        """

        return name.lower().strip() in self._sources

    def count(self) -> int:
        """
        Return total number of registered sources.
        """

        return len(self._sources)

    def clear(self) -> None:
        """
        Remove all registered connectors.
        """

        self._sources.clear()

        logger.info("Source registry cleared.")

    def __len__(self) -> int:
        """
        Number of registered sources.
        """

        return len(self._sources)

    def __contains__(self, name: str) -> bool:
        """
        Enable:

        if "the_hindu" in registry:
        """

        return self.has_source(name)

    def __repr__(self) -> str:
        """
        String representation.
        """

        return (
            f"SourceRegistry("
            f"sources={self.list_sources()})"
        )