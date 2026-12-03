"""Use the asyncio backend without requiring a second async runtime."""

import pytest


@pytest.fixture
def anyio_backend():
    return "asyncio"
