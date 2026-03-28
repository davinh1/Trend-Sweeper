from __future__ import annotations

from abc import ABC, abstractmethod

from services.ingestion.src.models import IngestionBatch


class BaseConnector(ABC):
    connector_name: str
    official_api: bool = True
    enabled_by_default: bool = True

    @abstractmethod
    def fetch(self, query: str, limit: int = 25) -> IngestionBatch:
        raise NotImplementedError
