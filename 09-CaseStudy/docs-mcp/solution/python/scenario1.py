"""Search Microsoft Learn with the official MCP client."""

import argparse
import asyncio

from docs_client import DocsSearch, add_connection_arguments, connect_docs


async def run(search: DocsSearch, query: str | None) -> None:
    """Run one search or an interactive documentation lookup loop."""
    if query is not None:
        print(await search.search(query))
        return
    print("Microsoft Learn documentation search. Type 'exit' or 'quit' to stop.")
    while True:
        try:
            question = input("> ").strip()
        except EOFError:
            return
        if question.lower() in {"exit", "quit"}:
            return
        if not question:
            print("Query cannot be empty.")
            continue
        print(await search.search(question))


async def main() -> None:
    """Parse CLI arguments and open the MCP transport."""
    parser = argparse.ArgumentParser(description=__doc__)
    add_connection_arguments(parser)
    parser.add_argument("--query", help="Run one query instead of prompting.")
    args = parser.parse_args()
    async with connect_docs(args.server, legacy_server=args.legacy_server) as search:
        await run(search, args.query)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
