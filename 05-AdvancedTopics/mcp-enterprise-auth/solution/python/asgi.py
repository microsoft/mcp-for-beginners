"""A raw ASGI adapter so SDK OAuth providers can talk to the in-memory world.

TEACHING FIXTURE. Tests pass this app to `httpx2.ASGITransport`, which delivers
requests in-process. No port is bound and no socket is opened.
"""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import parse_qsl

from world import World


class WorldAsgiApp:
    def __init__(self, world: World) -> None:
        self.world = world

    async def __call__(self, scope: dict[str, Any], receive: Any, send: Any) -> None:
        if scope["type"] != "http":
            return
        headers = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope["headers"]}
        query = scope.get("query_string", b"").decode()
        url = f"{scope['scheme']}://{headers.get('host', '')}{scope['path']}" + (f"?{query}" if query else "")

        body = b""
        while True:
            message = await receive()
            body += message.get("body", b"")
            if not message.get("more_body", False):
                break

        content_type = headers.get("content-type", "")
        form = dict(parse_qsl(body.decode())) if "application/x-www-form-urlencoded" in content_type else None
        json_body = json.loads(body) if "json" in content_type and body else None

        result = self.world.dispatch(scope["method"], url, headers=headers, form=form, json_body=json_body)
        response_headers = [(b"content-type", b"application/json")]
        response_headers += [(k.encode(), v.encode()) for k, v in result.headers.items()]
        await send({"type": "http.response.start", "status": result.status, "headers": response_headers})
        await send({"type": "http.response.body", "body": result.json_bytes()})
