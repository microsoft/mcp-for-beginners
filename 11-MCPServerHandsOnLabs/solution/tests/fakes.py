"""Test-only external dependencies; production has no mock or bypass switch."""

from datetime import date
from typing import Any

from retail import DIMENSIONS, SearchMode, UnavailableError


class FakeRepository:
    def __init__(self) -> None:
        self.calls: list[tuple] = []
        self.fail = False

    async def schema(self, store_id: str) -> list[dict[str, Any]]:
        self.calls.append(("schema", store_id))
        return [{"table_name": "products", "column_name": "name", "data_type": "text"}]

    async def sales(self, store_id: str, start: date, end: date) -> list[dict[str, Any]]:
        self.calls.append(("sales", store_id, start, end))
        if self.fail:
            raise UnavailableError("Database request failed")
        return [{"name": "Rain jacket", "units": 2, "revenue": "160.00"}]

    async def search(
        self, store_id: str, vector: list[float], query: str, limit: int,
        mode: SearchMode, exclude_product: int = -1,
    ) -> list[dict[str, Any]]:
        self.calls.append(("search", store_id, query, limit, mode))
        rows = [
            {"product_id": 1, "name": "Rain jacket", "similarity": 1.0},
            {"product_id": 2, "name": "Work boots", "similarity": 0.8},
        ]
        return [row for row in rows if row["product_id"] != exclude_product][:limit]

    async def product_vector(self, store_id: str, product_id: int) -> list[float]:
        self.calls.append(("product_vector", store_id, product_id))
        return [1.0] + [0.0] * (DIMENSIONS - 1)

    async def health(self, store_id: str) -> list[dict[str, Any]]:
        self.calls.append(("health", store_id))
        return [{"ready": 1}]


class FakeEmbedder:
    def __init__(self) -> None:
        self.calls: list[str] = []

    async def embed(self, text: str) -> list[float]:
        self.calls.append(text)
        return [1.0] + [0.0] * (DIMENSIONS - 1)
