"""Show the exact URL, ask before opening it, and never fetch it yourself."""

import argparse
import asyncio
from pathlib import Path
import sys
from urllib.parse import urlsplit
import webbrowser

import httpx2
from mcp import Client, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client
from mcp.types import DiscoverResult, ElicitRequestURLParams, ElicitResult, InputRequiredResult

from client import known

MAX_ROUNDS = 5
LOOPBACK = {"127.0.0.1", "localhost", "::1"}


def plain(text: str, *, ascii_only: bool = False) -> str:
    """Stop server text from sending terminal control codes; optionally expose look-alike letters."""
    return "".join(c if c.isprintable() and (c.isascii() or not ascii_only) else f"\\u{ord(c):04x}" for c in text)


def inspect_url(url: str) -> tuple[str, list[str]]:
    """Return the destination to highlight and any warnings. Reads text only; never connects."""
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.hostname:
        raise ValueError("only http and https URLs with a host can be opened")
    host = parts.hostname
    warnings = []
    if parts.username is not None:
        warnings.append("Text before '@' isn't the destination. Trust only the host shown above.")
    if not host.isascii() or any(label.startswith("xn--") for label in host.split(".")):
        warnings.append("The host uses Punycode or non-ASCII characters and might imitate another site.")
    if parts.scheme == "http":
        warnings.append("Loopback HTTP is for local development only." if host in LOOPBACK
                        else "This page isn't HTTPS. Don't enter secrets.")
    return parts.netloc.rpartition("@")[2], warnings


def ask_consent(server: str, message: str, url: str, host: str, warnings: list[str]) -> str:
    print(f"{server} asks you to open a page in your browser.")
    print(f"Reason: {plain(message)}")
    print(f"Full URL: {plain(url, ascii_only=True)}")
    print(f"Destination: >>> {plain(host, ascii_only=True)} <<<")
    for warning in warnings:
        print(f"Warning: {warning}")
    answer = input("open / decline / cancel: ").strip().lower()
    if answer in {"open", "decline"}:
        return answer
    print("Cancelled; unrecognized input is never consent.")
    return "cancel"


def ask_ready() -> str:
    answer = input("Finish in the browser, then press Enter to retry (or type cancel): ").strip().lower()
    return "cancel" if answer == "cancel" else "retry"


def print_only(url: str) -> bool:
    print("Copy the full URL above into your browser.")
    return True


class UrlModeUser:
    """Answers URL-mode input requests on behalf of the person at this terminal."""

    def __init__(self, server="The server", *, consent=ask_consent, browser=webbrowser.open, ready=ask_ready):
        self.server, self.consent, self.browser, self.ready = server, consent, browser, ready
        self.opened: set[str] = set()

    async def __call__(self, context, params) -> ElicitResult:
        if not isinstance(params, ElicitRequestURLParams):
            # The Python SDK advertises form and URL modes together; this client renders URL mode only.
            print("This client handles URL-mode requests only; cancelling.")
            return ElicitResult(action="cancel")
        if params.url in self.opened:
            print("The server says the browser step isn't finished yet.")
        else:
            try:
                host, warnings = inspect_url(params.url)
            except ValueError as error:
                print(f"Cancelled: {error}.")
                return ElicitResult(action="cancel")
            choice = self.consent(self.server, params.message, params.url, host, warnings)
            if choice != "open":
                return ElicitResult(action="decline" if choice == "decline" else "cancel")
            self.opened.add(params.url)
            if not self.browser(params.url):
                print("Couldn't start a browser. Copy the full URL above into your browser.")
        if self.ready() == "cancel":
            return ElicitResult(action="cancel")
        # Accept means "I consented and want you to check"; the server decides the outcome.
        return ElicitResult(action="accept")


async def call_with_browser_step(session, user: UrlModeUser, name: str, arguments: dict) -> str:
    result = known(await session.call_tool(name, arguments, allow_input_required=True))
    for _ in range(MAX_ROUNDS):
        if not isinstance(result, InputRequiredResult):
            text = result.content[0].text
            return f"error: {text}" if result.is_error else f"complete: {text}"
        print("input_required: original request has ended")
        responses = {}
        for key, request in (result.input_requests or {}).items():
            if request.method != "elicitation/create":
                raise RuntimeError("Unsupported input request")
            responses[key] = await user(None, request.params)
        result = known(await session.call_tool(
            name, arguments, input_responses=responses,
            request_state=result.request_state, allow_input_required=True,
        ))
    raise RuntimeError("Too many input rounds; stopping")


async def main(url: str | None, *, city: str = "Seattle", user: UrlModeUser | None = None) -> str:
    user = user or UrlModeUser()
    async with httpx2.AsyncClient(headers={"Authorization": "Bearer local-alice"}, trust_env=False) as http:
        transport = streamable_http_client(url, http_client=http) if url else StdioServerParameters(
            command=sys.executable, args=[str(Path(__file__).with_name("url_server.py"))],
        )
        # Supplying any elicitation callback makes the SDK advertise form and URL modes.
        async with Client(transport, mode="2026-07-28", elicitation_callback=user) as client:
            discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            name = client.server_info.name if client.server_info else "Unnamed server"
            user.server = f'Server "{plain(name)}" ({url or "STDIO: url_server.py"})'
            outcome = await call_with_browser_step(client.session, user, "demo_forecast", {"city": city})
            print(outcome)
            return outcome


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url")
    parser.add_argument("--city", default="Seattle")
    parser.add_argument("--no-browser", action="store_true", help="print the URL instead of opening a browser")
    options = parser.parse_args()
    browser = print_only if options.no_browser else webbrowser.open
    asyncio.run(main(options.url, city=options.city, user=UrlModeUser(browser=browser)))
