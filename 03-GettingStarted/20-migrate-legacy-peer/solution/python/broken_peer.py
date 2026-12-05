"""A stdio peer that never gives a usable answer.

- `silent` (default): reads every request and never replies, like a hung
  process or a legacy server that ignores methods it doesn't know.
- `garbage`: replies to every request with a line that isn't JSON-RPC, like a
  wrapper script that prints to stdout.

Neither mode reveals an era, so a client can only bound how long it waits.
"""

import argparse

from frozen_wire import Message, serve


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["silent", "garbage"], default="silent")
    options = parser.parse_args()

    def handle(message: Message) -> list[Message | str]:
        if options.mode == "garbage" and "id" in message:
            return ["<html>502 Bad Gateway</html>"]
        return []

    serve(handle)


if __name__ == "__main__":
    main()
