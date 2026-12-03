"""Opt-in real RLS checks against an ALREADY provisioned, seeded lab database."""

import asyncio
import os
from datetime import date

import asyncpg
import pytest

from retail import PostgresRepository


@pytest.mark.anyio
async def test_live_rls_pool_reuse_and_read_only_role():
    dsn = os.environ.get("TEST_DATABASE_URL")
    if not dsn:
        pytest.skip("UNVERIFIED: set TEST_DATABASE_URL to a restricted login in a seeded lab database")
    pool = await asyncpg.create_pool(dsn, min_size=1, max_size=1, command_timeout=5)
    try:
        async with pool.acquire() as connection:
            role = await connection.fetchrow(
                "SELECT rolsuper, rolbypassrls FROM pg_roles WHERE rolname = current_user"
            )
            assert not role["rolsuper"] and not role["rolbypassrls"]
            assert await connection.fetchval("SELECT count(*) FROM retail.products") == 0
        repository = PostgresRepository(pool)
        seattle, redmond = await asyncio.gather(
            repository.sales("seattle", date(2026, 1, 1), date(2027, 1, 1)),
            repository.sales("redmond", date(2026, 1, 1), date(2027, 1, 1)),
        )
        assert seattle == [{"name": "Rain jacket", "units": 2, "revenue": "160.00"}]
        assert redmond == [{"name": "Garden gloves", "units": 3, "revenue": "36.00"}]
        assert await repository.sales("unknown", date(2026, 1, 1), date(2027, 1, 1)) == []
        with pytest.raises(RuntimeError):
            async with repository.connection("seattle") as connection:
                assert await connection.fetchval("SELECT count(*) FROM retail.products") == 2
                raise RuntimeError("force rollback")
        async with pool.acquire() as connection:
            assert await connection.fetchval("SELECT nullif(current_setting('app.store_id', true), '')") is None
            assert await connection.fetchval("SELECT count(*) FROM retail.products") == 0
            with pytest.raises(asyncpg.InsufficientPrivilegeError):
                await connection.execute("DELETE FROM retail.products")
    finally:
        await pool.close()
