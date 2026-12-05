"""A tiny round-robin reverse proxy with no session affinity, standing in for platform ingress.

Each request goes to the next replica in turn. The proxy never pins a caller to a replica.
"""

import argparse
import asyncio
import json
import os
import re
import secrets
import socket
import sys
import time

import httpx2
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
import uvicorn

LOOPBACK = {"127.0.0.1", "localhost"}
HOP_BY_HOP = {"connection", "keep-alive", "proxy-authenticate", "proxy-authorization", "te", "trailer",
              "transfer-encoding", "upgrade", "host", "content-length"}
LOCAL_UPSTREAM = re.compile(r"^http://127\.0\.0\.1:\d{1,5}$")
TRACEPARENT = re.compile(r"^00-([0-9a-f]{32})-([0-9a-f]{16})-[0-9a-f]{2}$")


def log(event: str, **fields) -> None:
    print(json.dumps({"event": event, "ts": round(time.time(), 3), **fields}), file=sys.stderr, flush=True)


def describe(body: bytes) -> dict:
    """Read JSON-RPC routing facts for the log. The proxy never rewrites the body."""
    try:
        message = json.loads(body)
        meta = (message.get("params") or {}).get("_meta") or {}
        match = TRACEPARENT.match(str(meta.get("traceparent", "")))
        return {"jsonrpc_id": str(message.get("id")), "method": message.get("method"),
                "trace_id": match[1] if match else None, "parent_span_id": match[2] if match else None}
    except (ValueError, AttributeError):
        return {}


class Balancer:
    def __init__(self, upstreams: dict[str, str], admin_token: str | None) -> None:
        self.names = list(upstreams)
        self.urls = dict(upstreams)
        self.admin_token = admin_token
        self.next = 0
        self.counts = {name: {"forwarded": 0, "connect_failures": 0, "after_send_failures": 0} for name in upstreams}
        self.http = httpx2.AsyncClient(trust_env=False, timeout=httpx2.Timeout(30.0, connect=2.0))

    def order(self) -> list[str]:
        """Strict round-robin start, then the others as failover candidates."""
        start = self.next
        self.next = (self.next + 1) % len(self.names)
        return self.names[start:] + self.names[:start]

    async def __call__(self, scope, receive, send):
        if scope["type"] == "lifespan":
            while True:
                event = await receive()
                if event["type"] == "lifespan.shutdown":
                    await self.http.aclose()
                await send({"type": event["type"] + ".complete"})
                if event["type"] == "lifespan.shutdown":
                    return
        if scope["type"] != "http":
            return
        request = Request(scope, receive)
        if request.url.hostname not in LOOPBACK:
            await Response("Loopback only", status_code=403)(scope, receive, send)
            return
        if scope["path"] == "/_balancer/healthz":
            await JSONResponse({"ok": True, "upstreams": self.urls, "counts": self.counts})(scope, receive, send)
            return
        if scope["path"].startswith("/_balancer/"):
            await self.admin(request, scope, receive, send)
            return
        await self.forward(request, scope, receive, send)

    async def admin(self, request: Request, scope, receive, send) -> None:
        """Register a restarted replica's new address. Needs the admin token; loopback URLs only."""
        name = scope["path"].removeprefix("/_balancer/upstreams/")
        supplied = request.headers.get("authorization", "").removeprefix("Bearer ")
        if request.method != "PUT" or name not in self.urls:
            await Response("Not found", status_code=404)(scope, receive, send)
            return
        if not self.admin_token or not secrets.compare_digest(supplied, self.admin_token):
            await Response("Forbidden", status_code=403)(scope, receive, send)
            return
        try:
            url = (await request.json()).get("url", "")
        except (ValueError, AttributeError):
            url = ""
        if not isinstance(url, str) or not LOCAL_UPSTREAM.match(url):
            await Response("Upstream must be http://127.0.0.1:<port>", status_code=400)(scope, receive, send)
            return
        self.urls[name] = url
        log("upstream_registered", upstream=name, url=url)
        await Response(status_code=204)(scope, receive, send)

    async def forward(self, request: Request, scope, receive, send) -> None:
        body = await request.body()
        facts = describe(body)
        headers = [(k, v) for k, v in request.headers.raw if k.decode("latin-1").lower() not in HOP_BY_HOP]
        target = scope["path"] + (f"?{scope['query_string'].decode()}" if scope["query_string"] else "")
        for name in self.order():
            started = time.perf_counter()
            outbound = self.http.build_request(request.method, self.urls[name] + target, headers=headers, content=body)
            try:
                upstream = await self.http.send(outbound, stream=True)
            except (httpx2.ConnectError, httpx2.ConnectTimeout):
                # The request never reached this replica, so trying the next one is safe.
                self.counts[name]["connect_failures"] += 1
                log("failover", upstream=name, **facts)
                continue
            except httpx2.TransportError as error:
                # Sent, then lost. The replica may have committed, so only the caller can retry,
                # and only with the same operation key.
                self.counts[name]["after_send_failures"] += 1
                log("upstream_lost", upstream=name, error=type(error).__name__, **facts)
                await Response("Upstream failed after the request was sent; it may have run. "
                               "Retry with the same operation key.", status_code=502,
                               headers={"x-replica": name, "x-upstream-error": "after-send"})(scope, receive, send)
                return
            self.counts[name]["forwarded"] += 1
            try:
                reply_headers = [(k.encode("latin-1"), v.encode("latin-1")) for k, v in upstream.headers.multi_items()
                                 if k.lower() not in HOP_BY_HOP]
                await send({"type": "http.response.start", "status": upstream.status_code, "headers": reply_headers})
                try:
                    async for chunk in upstream.aiter_raw():
                        await send({"type": "http.response.body", "body": chunk, "more_body": True})
                except httpx2.TransportError:
                    log("upstream_stream_cut", upstream=name, **facts)
                await send({"type": "http.response.body", "body": b""})
            finally:
                await upstream.aclose()
            log("forward", upstream=name, status=upstream.status_code,
                ms=round((time.perf_counter() - started) * 1000, 3), **facts)
            return
        await Response("No replica reachable", status_code=503)(scope, receive, send)


async def serve(upstreams: dict[str, str], port: int) -> None:
    balancer = Balancer(upstreams, os.environ.get("TWO_REPLICAS_ADMIN_TOKEN"))
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.bind(("127.0.0.1", port))
    server = uvicorn.Server(uvicorn.Config(balancer, log_level="warning", access_log=False, lifespan="on"))
    task = asyncio.create_task(server.serve(sockets=[listener]))
    try:
        while not server.started:
            if task.done():
                await task
                raise RuntimeError("Balancer stopped before readiness")
            await asyncio.sleep(0.01)
        print(json.dumps({"url": f"http://127.0.0.1:{listener.getsockname()[1]}", "replica": "balancer",
                          "pid": os.getpid()}), flush=True)
        await task
    finally:
        server.should_exit = True
        listener.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", action="append", required=True, metavar="NAME=http://127.0.0.1:PORT")
    parser.add_argument("--port", type=int, default=0)
    options = parser.parse_args()
    pairs = dict(item.split("=", 1) for item in options.upstream)
    if not all(LOCAL_UPSTREAM.match(url) for url in pairs.values()):
        raise SystemExit("Upstreams must be http://127.0.0.1:<port>")
    asyncio.run(serve(pairs, options.port))
