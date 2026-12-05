"""Elective (Beta extension): serve a Server Card on loopback, then check it against server/discover."""

import argparse
import asyncio
import json

from server import build_fixture, loopback_http
from server_card import check_server_card


async def main(card_variant: str) -> None:
    fixture = build_fixture("trusted")
    async with loopback_http(fixture, card_variant) as origin:
        report = (await check_server_card(origin)).as_dict()
        report["accept_header_sent"] = fixture.card_requests[0]["accept"] if fixture.card_requests else None
    # The port is ephemeral, so replace it to keep the printed report stable.
    print(json.dumps(report, indent=2).replace(origin, "http://127.0.0.1:<port>"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--card", choices=("accurate", "drifted", "invalid"), default="accurate")
    asyncio.run(main(parser.parse_args().card))
