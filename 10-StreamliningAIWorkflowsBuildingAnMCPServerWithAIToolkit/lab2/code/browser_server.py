"""A current-protocol Playwright adapter for a bundled, network-free lesson page."""

import argparse
import os
from pathlib import Path

from mcp import types
from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from playwright.async_api import Route, async_playwright
from pydantic import BaseModel

server = MCPServer("lesson_browser", version="1.0.0")
PAGE = Path(__file__).with_name("lesson.html").read_text(encoding="utf-8")
LESSON_URL = "https://lesson.invalid/"


class PageSummary(BaseModel):
    """Content extracted by a real headless browser, not by an LLM."""

    url: str
    title: str
    headings: list[str]
    text: str


@server.tool(annotations=types.ToolAnnotations(
    readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False
))
async def inspect_lesson_page() -> PageSummary:
    """Navigate the bundled lesson page with Chromium and extract its visible content."""
    async def route_request(route: Route) -> None:
        if route.request.url == LESSON_URL:
            await route.fulfill(status=200, content_type="text/html", body=PAGE)
        else:
            await route.abort()

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=True)
        try:
            context = await browser.new_context(service_workers="block")
            try:
                await context.route("**/*", route_request)
                page = await context.new_page()
                await page.goto(LESSON_URL, wait_until="domcontentloaded", timeout=15000)
                return PageSummary(
                    url=page.url,
                    title=await page.title(),
                    headings=await page.locator("h1, h2").all_text_contents(),
                    text=await page.locator("body").inner_text(),
                )
            finally:
                await context.close()
        finally:
            await browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transport", choices=["stdio", "http"])
    args = parser.parse_args()
    if args.transport == "stdio":
        server.run(transport="stdio")
    else:
        port = int(os.environ.get("PORT", "3001"))
        server.run(
            transport="streamable-http", host="127.0.0.1", port=port,
            stateless_http=True, json_response=True,
            transport_security=TransportSecuritySettings(
                allowed_hosts=[f"127.0.0.1:{port}"],
                allowed_origins=[f"http://127.0.0.1:{port}"],
            ),
        )
