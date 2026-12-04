"""Test-only composition root for real stdio wire tests."""

import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from retail import Principal
from server import create_server
from tests.fakes import FakeEmbedder, FakeRepository

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)  # stderr, like server.main()
    create_server(FakeRepository(), FakeEmbedder(), Principal(frozenset({"seattle"}))).run(transport="stdio")
