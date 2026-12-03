"""Check transaction scoping and parameterization without claiming real RLS."""

import json
import asyncio
from contextlib import asynccontextmanager
from datetime import date
from unittest.mock import AsyncMock

import asyncpg
import pytest

from retail import DIMENSIONS, PostgresRepository, UnavailableError, vector_literal


class Pool:
    def __init__(self):
        self.events = []
        self.connection = AsyncMock(spec=asyncpg.Connection)
        self.connection.fetch.return_value = [{"ready": 1}]
        self.connection.transaction = self.transaction

    @asynccontextmanager
    async def transaction(self, *, readonly):
        self.events.append(("begin", readonly))
        try:
            yield
        except BaseException:
            self.events.append(("rollback",))
            raise
        else:
            self.events.append(("commit",))

    @asynccontextmanager
    async def acquire(self):
        self.events.append(("acquire",))
        try:
            yield self.connection
        finally:
            self.events.append(("release",))


@pytest.mark.anyio
async def test_context_is_transaction_local_and_every_operation_sets_it():
    pool = Pool()
    repository = PostgresRepository(pool)
    for store in ("seattle", "redmond"):
        await repository.sales(store, date(2026, 1, 1), date(2026, 2, 1))
    assert pool.events == [("acquire",), ("begin", True), ("commit",), ("release",)] * 2
    assert pool.connection.execute.await_args_list[0].args == (
        "SELECT set_config('app.store_id', $1, true)", "seattle",
    )
    assert pool.connection.execute.await_args_list[1].args[1] == "redmond"
    sql, *args = pool.connection.fetch.await_args.args
    assert "redmond" not in sql
    assert args == ["redmond", date(2026, 1, 1), date(2026, 2, 1)]


@pytest.mark.anyio
async def test_failed_query_rolls_back_before_release_and_error_is_redacted():
    pool = Pool()
    pool.connection.fetch.side_effect = asyncpg.PostgresError("private database detail")
    with pytest.raises(UnavailableError, match="^Database request failed$"):
        await PostgresRepository(pool).health("seattle")
    assert pool.events == [("acquire",), ("begin", True), ("rollback",), ("release",)]


@pytest.mark.anyio
async def test_cancellation_rolls_back_and_releases_connection():
    pool = Pool()
    pool.connection.fetch.side_effect = asyncio.CancelledError
    with pytest.raises(asyncio.CancelledError):
        await PostgresRepository(pool).health("seattle")
    assert pool.events == [("acquire",), ("begin", True), ("rollback",), ("release",)]


@pytest.mark.anyio
async def test_search_binds_text_and_vector_values():
    pool = Pool()
    vector = [1.0] + [0.0] * (DIMENSIONS - 1)
    query = "rain ' garden"
    await PostgresRepository(pool).search("seattle", vector, query, 3, "hybrid")
    sql, *args = pool.connection.fetch.await_args.args
    assert query not in sql
    assert args[0] == "seattle"
    assert json.loads(args[1]) == vector
    assert args[2:] == [query, True, -1, 3]


@pytest.mark.parametrize("vector", [[0.0] * DIMENSIONS, [1.0], [float("nan")] * DIMENSIONS])
def test_invalid_vectors_are_rejected(vector):
    with pytest.raises(ValueError):
        vector_literal(vector)
