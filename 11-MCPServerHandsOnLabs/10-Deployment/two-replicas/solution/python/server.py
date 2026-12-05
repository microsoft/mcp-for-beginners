"""One MCP replica: a stateless Streamable HTTP server whose state lives in a shared SQLite file.

Start two of these as separate OS processes with the same --store path. Neither process keeps
caller state in memory, so any replica can serve any request.
"""

import argparse
import asyncio
from contextvars import ContextVar
from dataclasses import dataclass
import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import socket
import sqlite3
import sys
import threading
import time

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
import uvicorn

VERSION = "2026-07-28"
LOOPBACK = {"127.0.0.1", "localhost"}
# Public teaching credentials. They're accepted only when the replica listens on loopback.
LOCAL_TOKENS = {"local-alice": "alice", "local-bob": "bob"}
ITEMS = ("apple", "bread", "cheese", "milk")
BASKET_TTL_SECONDS = 900
OPERATION_TTL_SECONDS = 3600
MAX_LIVE_BASKETS_PER_OWNER = 20
MAX_ITEMS_PER_BASKET = 20
OPERATION_KEY = re.compile(r"^[A-Za-z0-9_-]{8,64}$")
TRACEPARENT = re.compile(r"^00-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})$")
CALLER: ContextVar[str] = ContextVar("caller")


def log(event: str, **fields) -> None:
    """Write one structured JSON line to stderr; stdout carries only the ready line."""
    print(json.dumps({"event": event, "ts": round(time.time(), 3), **fields}), file=sys.stderr, flush=True)


@dataclass
class Tally:
    read_tx: int = 0
    write_tx: int = 0
    statements: int = 0


class Store:
    """Shared external store. Every operation opens its own short transaction."""

    def __init__(self, path: str) -> None:
        self.path = path
        self.lock = threading.Lock()
        self.counts = {"read_tx": 0, "write_tx": 0, "statements": 0, "setup_tx": 0, "health_pings": 0}
        with self._transaction(write=True, tally=Tally(), counted=False) as run:
            run("CREATE TABLE IF NOT EXISTS baskets (id TEXT PRIMARY KEY, owner TEXT NOT NULL, "
                "created_by TEXT NOT NULL, expires_at REAL NOT NULL)")
            run("CREATE TABLE IF NOT EXISTS items (basket_id TEXT NOT NULL, position INTEGER NOT NULL, "
                "item TEXT NOT NULL, added_by TEXT NOT NULL, PRIMARY KEY (basket_id, position))")
            run("CREATE TABLE IF NOT EXISTS operations (owner TEXT NOT NULL, key TEXT NOT NULL, "
                "fingerprint TEXT NOT NULL, result TEXT NOT NULL, created_at REAL NOT NULL, "
                "PRIMARY KEY (owner, key))")
        with self.lock:
            self.counts["setup_tx"] += 1

    def _connect(self) -> sqlite3.Connection:
        # Autocommit mode so BEGIN IMMEDIATE takes the write lock up front.
        db = sqlite3.connect(self.path, timeout=5.0, isolation_level=None)
        db.execute("PRAGMA busy_timeout = 5000")
        return db

    @contextlib.contextmanager
    def _transaction(self, *, write: bool, tally: Tally, counted: bool = True):
        db = self._connect()
        statements = 0

        def run(sql: str, params: tuple = ()):
            nonlocal statements
            statements += 1
            return db.execute(sql, params)

        try:
            db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield run
            db.execute("COMMIT")
        except BaseException:
            if db.in_transaction:
                db.execute("ROLLBACK")
            raise
        finally:
            db.close()
            kind = "write_tx" if write else "read_tx"
            setattr(tally, kind, getattr(tally, kind) + 1)
            tally.statements += statements
            if counted:
                with self.lock:
                    self.counts[kind] += 1
                    self.counts["statements"] += statements

    def ping(self) -> bool:
        with self.lock:
            self.counts["health_pings"] += 1
        try:
            with contextlib.closing(self._connect()) as db:
                db.execute("SELECT 1").fetchone()
            return True
        except sqlite3.Error:
            return False

    def snapshot(self) -> dict[str, int]:
        with self.lock:
            return dict(self.counts)

    @staticmethod
    def _purge(run, now: float) -> None:
        run("DELETE FROM items WHERE basket_id IN (SELECT id FROM baskets WHERE expires_at <= ?)", (now,))
        run("DELETE FROM baskets WHERE expires_at <= ?", (now,))
        run("DELETE FROM operations WHERE created_at <= ?", (now - OPERATION_TTL_SECONDS,))

    @staticmethod
    def _owned(run, basket_id: str, owner: str, now: float) -> bool:
        row = run("SELECT 1 FROM baskets WHERE id = ? AND owner = ? AND expires_at > ?",
                  (basket_id, owner, now)).fetchone()
        return row is not None

    @staticmethod
    def _items(run, basket_id: str) -> list[str]:
        return [row[0] for row in run("SELECT item FROM items WHERE basket_id = ? ORDER BY position", (basket_id,))]

    @staticmethod
    def _replay(run, owner: str, key: str, fingerprint: str) -> dict | None:
        row = run("SELECT fingerprint, result FROM operations WHERE owner = ? AND key = ?", (owner, key)).fetchone()
        if row is None:
            return None
        if row[0] != fingerprint:
            raise ToolError("Operation key already used for a different request")
        return json.loads(row[1])

    def create_basket(self, owner: str, key: str, fingerprint: str, replica: str, tally: Tally) -> tuple[dict, bool]:
        now = time.time()
        with self._transaction(write=True, tally=tally) as run:
            self._purge(run, now)
            if (stored := self._replay(run, owner, key, fingerprint)) is not None:
                return stored, True
            live = run("SELECT COUNT(*) FROM baskets WHERE owner = ?", (owner,)).fetchone()[0]
            if live >= MAX_LIVE_BASKETS_PER_OWNER:
                raise ToolError("Basket limit reached; wait for expiry")
            basket_id = secrets.token_urlsafe(24)
            run("INSERT INTO baskets VALUES (?, ?, ?, ?)", (basket_id, owner, replica, now + BASKET_TTL_SECONDS))
            outcome = {"basket_id": basket_id, "items": [], "committed_by": replica}
            run("INSERT INTO operations VALUES (?, ?, ?, ?, ?)", (owner, key, fingerprint, json.dumps(outcome), now))
            return outcome, False

    def add_item(self, owner: str, basket_id: str, item: str, key: str, fingerprint: str,
                 replica: str, tally: Tally) -> tuple[dict, bool]:
        now = time.time()
        with self._transaction(write=True, tally=tally) as run:
            self._purge(run, now)
            # Same answer for "missing", "expired", and "someone else's": no existence oracle.
            if not self._owned(run, basket_id, owner, now):
                raise ToolError("Basket unavailable")
            if (stored := self._replay(run, owner, key, fingerprint)) is not None:
                return stored, True
            items = self._items(run, basket_id)
            if len(items) >= MAX_ITEMS_PER_BASKET:
                raise ToolError("Basket is full")
            run("INSERT INTO items VALUES (?, ?, ?, ?)", (basket_id, len(items), item, replica))
            outcome = {"basket_id": basket_id, "items": [*items, item], "committed_by": replica}
            run("INSERT INTO operations VALUES (?, ?, ?, ?, ?)", (owner, key, fingerprint, json.dumps(outcome), now))
            return outcome, False

    def view_basket(self, owner: str, basket_id: str, tally: Tally) -> dict:
        now = time.time()
        with self._transaction(write=False, tally=tally) as run:
            if not self._owned(run, basket_id, owner, now):
                raise ToolError("Basket unavailable")
            return {"basket_id": basket_id, "items": self._items(run, basket_id), "committed_by": None}


class BasketView(BaseModel):
    basket_id: str
    items: list[str]
    replica: str
    pid: int
    committed_by: str | None
    replayed: bool
    trace_id: str
    span_id: str


def fingerprint(tool: str, **arguments: str) -> str:
    return hashlib.sha256(json.dumps({"tool": tool, **arguments}, sort_keys=True).encode()).hexdigest()


def trace_from(ctx: Context) -> tuple[str, str | None]:
    """Continue the caller's W3C trace from the reserved `_meta.traceparent` key, or start one."""
    meta = ctx.request_context.meta or {}
    match = TRACEPARENT.match(str(meta.get("traceparent", "")))
    if match and set(match[1]) != {"0"} and set(match[2]) != {"0"}:
        return match[1], match[2]
    return secrets.token_hex(16), None


def create_server(store: Store, replica: str, stats: dict, crash_marker: Path | None) -> MCPServer:
    server = MCPServer(f"Two-replica basket {replica}")
    pid = os.getpid()

    def record(tool: str, ctx: Context, key: str | None, outcome: str, tally: Tally, started: float,
               trace_id: str, parent: str | None, span_id: str) -> None:
        with store.lock:
            stats["tool_calls"][outcome] = stats["tool_calls"].get(outcome, 0) + 1
        log("tool_call", replica=replica, pid=pid, tool=tool, principal=CALLER.get(),
            jsonrpc_id=str(ctx.request_id), trace_id=trace_id, parent_span_id=parent, span_id=span_id,
            operation_key=key, outcome=outcome, store_read_tx=tally.read_tx, store_write_tx=tally.write_tx,
            store_statements=tally.statements, ms=round((time.perf_counter() - started) * 1000, 3))

    def run_tool(tool: str, ctx: Context, key: str | None, action) -> BasketView:
        started = time.perf_counter()
        trace_id, parent = trace_from(ctx)
        span_id = secrets.token_hex(8)
        tally = Tally()
        try:
            if key is not None and not OPERATION_KEY.match(key):
                raise ToolError("operation_key must be 8-64 letters, digits, '-' or '_'")
            outcome, replayed = action(tally)
        except ToolError as error:
            status = "denied" if str(error) == "Basket unavailable" else "error"
            record(tool, ctx, key, status, tally, started, trace_id, parent, span_id)
            raise
        except Exception:
            record(tool, ctx, key, "error", tally, started, trace_id, parent, span_id)
            raise
        record(tool, ctx, key, "replayed" if replayed else "ok", tally, started, trace_id, parent, span_id)
        if key is not None and not replayed:
            crash_if_armed(key)
        return BasketView(**outcome, replica=replica, pid=pid, replayed=replayed, trace_id=trace_id, span_id=span_id)

    def crash_if_armed(key: str) -> None:
        """Test hook: die after the commit and before the response, like a recycled replica."""
        if crash_marker is None:
            return
        try:
            armed = crash_marker.read_text(encoding="utf-8").strip()
        except FileNotFoundError:
            return
        if armed == key:
            crash_marker.unlink(missing_ok=True)
            log("crash_after_commit", replica=replica, pid=pid, operation_key=key)
            os._exit(70)

    @server.tool()
    def create_basket(operation_key: str, ctx: Context) -> BasketView:
        """Create a short-lived basket owned by the caller. Reuse operation_key only to retry."""
        return run_tool("create_basket", ctx, operation_key, lambda tally: store.create_basket(
            CALLER.get(), operation_key, fingerprint("create_basket"), replica, tally))

    @server.tool()
    def add_item(basket_id: str, item: str, operation_key: str, ctx: Context) -> BasketView:
        """Add an allowlisted item (apple, bread, cheese, milk). Reuse operation_key only to retry."""
        def action(tally: Tally):
            if item not in ITEMS:
                raise ToolError("Unknown item; choose apple, bread, cheese or milk")
            return store.add_item(CALLER.get(), basket_id, item, operation_key,
                                  fingerprint("add_item", basket_id=basket_id, item=item), replica, tally)
        return run_tool("add_item", ctx, operation_key, action)

    @server.tool()
    def view_basket(basket_id: str, ctx: Context) -> BasketView:
        """Read a basket the caller owns. Safe to retry."""
        return run_tool("view_basket", ctx, None,
                        lambda tally: (store.view_basket(CALLER.get(), basket_id, tally), False))

    return server


class ReplicaBoundary:
    """Health and stats routes, Host and Origin checks, bearer-token identity, and a replica header."""

    def __init__(self, app, *, replica: str, store: Store, stats: dict, tokens: dict[str, str], local: bool):
        self.app, self.replica, self.store, self.stats = app, replica, store, stats
        self.tokens, self.local = tokens, local
        self.tag = [(b"x-replica", replica.encode()), (b"x-replica-pid", str(os.getpid()).encode())]

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def tagged(message):
            if message["type"] == "http.response.start":
                message = {**message, "headers": [*message.get("headers", []), *self.tag]}
            await send(message)

        request = Request(scope, receive)
        if scope["path"] == "/healthz" and request.method == "GET":
            healthy = await asyncio.to_thread(self.store.ping)
            body = {"ok": healthy, "replica": self.replica, "pid": os.getpid()}
            await JSONResponse(body, status_code=200 if healthy else 503)(scope, receive, tagged)
            return
        if (self.local and request.url.hostname not in LOOPBACK) or "origin" in request.headers:
            await Response("Non-browser clients on an allowed host only", status_code=403)(scope, receive, tagged)
            return
        if scope["path"] == "/stats" and self.local and request.method == "GET":
            with self.store.lock:
                counters = {"mcp_requests": self.stats["mcp_requests"], "tool_calls": dict(self.stats["tool_calls"])}
            body = {"replica": self.replica, "pid": os.getpid(), **counters, "store": self.store.snapshot()}
            await JSONResponse(body)(scope, receive, tagged)
            return
        scheme, _, token = request.headers.get("authorization", "").partition(" ")
        principal = self.tokens.get(token) if scheme.lower() == "bearer" else None
        if principal is None:
            await Response("Bearer token required", status_code=401,
                           headers={"www-authenticate": "Bearer"})(scope, receive, tagged)
            return
        with self.store.lock:
            self.stats["mcp_requests"] += 1
        context_token = CALLER.set(principal)
        try:
            await self.app(scope, receive, tagged)
        finally:
            CALLER.reset(context_token)


def deployment_settings(host: str) -> tuple[dict[str, str], list[str], bool]:
    """Fixture credentials on loopback; explicit secrets and allowed hosts anywhere else."""
    local = host in LOOPBACK
    if local:
        return LOCAL_TOKENS, ["127.0.0.1:*", "localhost:*"], True
    tokens = json.loads(os.environ.get("TWO_REPLICAS_TOKENS_JSON") or "{}")
    if not tokens or any(t in LOCAL_TOKENS or len(t) < 32 for t in tokens):
        raise SystemExit("Set TWO_REPLICAS_TOKENS_JSON to random tokens (32+ chars) before binding beyond loopback")
    hosts = [h.strip() for h in os.environ.get("TWO_REPLICAS_ALLOWED_HOSTS", "").split(",") if h.strip()]
    if not hosts:
        raise SystemExit("Set TWO_REPLICAS_ALLOWED_HOSTS to the public host name before binding beyond loopback")
    return tokens, [pattern for h in hosts for pattern in (h, f"{h}:*")], False


async def serve(options: argparse.Namespace) -> None:
    tokens, allowed_hosts, local = deployment_settings(options.host)
    if options.crash_marker and not local:
        raise SystemExit("--crash-marker is a loopback-only test hook")
    store = Store(options.store)
    stats: dict = {"mcp_requests": 0, "tool_calls": {}}
    marker = Path(options.crash_marker) if options.crash_marker else None
    security = TransportSecuritySettings(enable_dns_rebinding_protection=True, allowed_hosts=allowed_hosts)
    mcp_app = create_server(store, options.replica, stats, marker).streamable_http_app(
        stateless_http=True, json_response=True, transport_security=security,
    )
    app = ReplicaBoundary(mcp_app, replica=options.replica, store=store, stats=stats, tokens=tokens, local=local)
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.bind((options.host, options.port))
    server = uvicorn.Server(uvicorn.Config(app, log_level="warning", access_log=False, lifespan="on"))
    task = asyncio.create_task(server.serve(sockets=[listener]))
    try:
        while not server.started:
            if task.done():
                await task
                raise RuntimeError("Replica stopped before readiness")
            await asyncio.sleep(0.01)
        port = listener.getsockname()[1]
        print(json.dumps({"url": f"http://{options.host}:{port}", "replica": options.replica,
                          "pid": os.getpid()}), flush=True)
        log("ready", replica=options.replica, pid=os.getpid(), port=port)
        await task
    finally:
        server.should_exit = True
        listener.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replica", default=os.environ.get("CONTAINER_APP_REPLICA_NAME") or socket.gethostname())
    parser.add_argument("--store", default=os.environ.get("TWO_REPLICAS_STORE", "baskets.sqlite3"))
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--crash-marker", help="Loopback-only test hook; see test_two_replicas.py")
    asyncio.run(serve(parser.parse_args()))
