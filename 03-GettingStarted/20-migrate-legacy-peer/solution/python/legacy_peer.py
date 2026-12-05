"""A frozen 2025-11-25 stdio server: it knows `initialize`, not `server/discover`.

Real pre-2026 servers answer an unknown method in different ways. Pick one:

- `method-not-found` (default): JSON-RPC -32601, like TypeScript SDK 1.x.
- `invalid-params`: JSON-RPC -32602, like Python SDK 1.x.
- `implementation-defined`: JSON-RPC -32000 with a custom message.
- `empty-result`: a success result that isn't a DiscoverResult.
- `silent`: no reply at all.

Like some legacy servers, it doesn't check that `initialize` came first, so it
answers `tools/call` under 2025-11-25 rules even if a client skipped the
handshake.
"""

import argparse

from frozen_wire import Message, error, legacy_answer, result, serve

UNKNOWN_METHOD_REPLIES = {
    "method-not-found": (-32601, "Method not found"),
    "invalid-params": (-32602, "Invalid request parameters"),
    "implementation-defined": (-32000, "Server not initialized"),
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--discover-error",
        choices=[*UNKNOWN_METHOD_REPLIES, "empty-result", "silent"],
        default="method-not-found",
        help="How to answer a method this server doesn't know.",
    )
    parser.add_argument(
        "--bad-output",
        action="store_true",
        help="Return structured content that breaks the declared output schema.",
    )
    options = parser.parse_args()

    def handle(message: Message) -> list[Message | str]:
        if "id" not in message:
            return []  # notifications/initialized and friends need no reply
        answer = legacy_answer(message, bad_output=options.bad_output)
        if answer is not None:
            return [answer]
        if options.discover_error == "silent":
            return []
        if options.discover_error == "empty-result":
            return [result(message["id"], {})]
        code, text = UNKNOWN_METHOD_REPLIES[options.discover_error]
        return [error(message["id"], code, text)]

    serve(handle)


if __name__ == "__main__":
    main()
