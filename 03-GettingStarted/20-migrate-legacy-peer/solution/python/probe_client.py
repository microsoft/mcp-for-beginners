"""Probe an MCP peer, fall back to 2025-11-25 only on purpose, and prove which revision ran.

Try it against the frozen peers in this folder:

    python probe_client.py --peer modern
    python probe_client.py --peer legacy                 # fails loudly: no silent downgrade
    python probe_client.py --peer legacy --allow-legacy  # falls back because you said so
    python probe_client.py --record-traces               # rewrites traces/*.jsonl

The client follows the stdio backward-compatibility rules in
https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility
and the Streamable HTTP ones in
https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility
with one stricter lab rule: a permission or authentication error never
selects an era, so it never triggers a downgrade.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from collections.abc import AsyncIterator, Collection
from contextlib import AbstractAsyncContextManager, asynccontextmanager
from dataclasses import dataclass
from pathlib import Path
from types import TracebackType
from typing import IO, Any, Literal

import anyio
import httpx2
from mcp import ClientSession, Implementation, MCPError, StdioServerParameters, stdio_client, types
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.message import SessionMessage
from mcp_types.version import HANDSHAKE_PROTOCOL_VERSIONS, LATEST_MODERN_VERSION, MODERN_PROTOCOL_VERSIONS
from pydantic import ValidationError

HERE = Path(__file__).resolve().parent
TRACES = HERE / "traces"
CLIENT_INFO = Implementation(name="migration-lab", version="1.0.0")

# Recognized modern errors other than -32022. They prove the peer is modern,
# so they're never a reason to fall back.
OTHER_MODERN_ERRORS = {types.HEADER_MISMATCH, types.MISSING_REQUIRED_CLIENT_CAPABILITY}
# The frozen peers use -32010 (an implementation-defined code) for "permission denied".
PERMISSION_DENIED = -32010
AUTH_STATUSES = {401, 403}

Era = Literal["modern", "legacy"]


# --- Recording the wire ------------------------------------------------------


class TraceRecorder:
    """Collect every JSON-RPC message, plus negotiation events, in order.

    Records carry a sequence number but no timestamps, so two runs against the
    same frozen peer produce the same trace.
    """

    def __init__(self) -> None:
        self.records: list[dict[str, Any]] = []

    def message(self, direction: str, item: SessionMessage | Exception) -> None:
        if isinstance(item, SessionMessage):
            payload = item.message.model_dump(by_alias=True, mode="json", exclude_unset=True)
            self._add({"dir": direction, "message": payload})
        else:
            self._add({"dir": direction, "unparseable": type(item).__name__})

    def event(self, name: str, **fields: Any) -> None:
        self._add({"event": name, **fields})

    def _add(self, record: dict[str, Any]) -> None:
        self.records.append({"seq": len(self.records) + 1, **record})

    def last_status(self, method: str) -> int | None:
        """HTTP status of the most recent POST that carried `method`, if any."""
        for record in reversed(self.records):
            if record.get("event") == "http-status" and record.get("method") == method:
                return record["status"]
        return None

    def answered(self, method: str) -> bool:
        """Did the peer send a JSON-RPC reply to the most recent `method` request?"""
        request_id = None
        for record in reversed(self.records):
            message = record.get("message") or {}
            if record.get("dir") == "client->server" and message.get("method") == method:
                request_id = message.get("id")
                break
        return request_id is not None and any(
            record.get("dir") == "server->client" and (record.get("message") or {}).get("id") == request_id
            for record in self.records
        )

    def write(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            for record in self.records:
                handle.write(json.dumps(record) + "\n")


def read_trace(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


class _RecordingRead:
    def __init__(self, inner: Any, recorder: TraceRecorder) -> None:
        self._inner, self._recorder = inner, recorder

    @property
    def last_context(self) -> Any:
        return getattr(self._inner, "last_context", None)

    async def receive(self) -> SessionMessage | Exception:
        item = await self._inner.receive()
        self._recorder.message("server->client", item)
        return item

    async def aclose(self) -> None:
        await self._inner.aclose()

    def __aiter__(self) -> _RecordingRead:
        return self

    async def __anext__(self) -> SessionMessage | Exception:
        item = await self._inner.__anext__()
        self._recorder.message("server->client", item)
        return item

    async def __aenter__(self) -> _RecordingRead:
        await self._inner.__aenter__()
        return self

    async def __aexit__(self, *exc_info: Any) -> bool | None:
        return await self._inner.__aexit__(*exc_info)


class _RecordingWrite:
    def __init__(self, inner: Any, recorder: TraceRecorder) -> None:
        self._inner, self._recorder = inner, recorder

    async def send(self, item: SessionMessage, /) -> None:
        self._recorder.message("client->server", item)
        await self._inner.send(item)

    async def aclose(self) -> None:
        await self._inner.aclose()

    async def __aenter__(self) -> _RecordingWrite:
        await self._inner.__aenter__()
        return self

    async def __aexit__(self, *exc_info: Any) -> bool | None:
        return await self._inner.__aexit__(*exc_info)


class RecordingTransport:
    """Wrap any SDK transport so every message in either direction lands in a trace.

    It's a `mcp.client.Transport`, so it works with `ClientSession` and with
    `Client(server=RecordingTransport(...))`.
    """

    def __init__(self, inner: AbstractAsyncContextManager[Any], recorder: TraceRecorder) -> None:
        self._inner, self._recorder = inner, recorder

    async def __aenter__(self) -> tuple[Any, Any]:
        read_stream, write_stream = await self._inner.__aenter__()
        return _RecordingRead(read_stream, self._recorder), _RecordingWrite(write_stream, self._recorder)

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool | None:
        return await self._inner.__aexit__(exc_type, exc, traceback)


def peer_parameters(script: str, *args: str, env: dict[str, str] | None = None) -> StdioServerParameters:
    """Launch one of the frozen peers in this folder with the current interpreter."""
    return StdioServerParameters(
        command=sys.executable, args=[str(HERE / script), *args], env=env or {}, cwd=str(HERE)
    )


def stdio_transport(
    parameters: StdioServerParameters, recorder: TraceRecorder, errlog: IO[str] = sys.stderr
) -> RecordingTransport:
    return RecordingTransport(stdio_client(parameters, errlog=errlog), recorder)


@asynccontextmanager
async def http_transport(url: str, recorder: TraceRecorder, *, timeout: float = 5.0) -> AsyncIterator[tuple[Any, Any]]:
    """Streamable HTTP with the status code of every POST written to the trace.

    The SDK turns a bare 401 or 403 into a generic JSON-RPC error, so the
    status is the only reliable sign that a request failed on auth.
    """

    async def record_status(response: httpx2.Response) -> None:
        try:
            method = json.loads(response.request.content).get("method")
        except (ValueError, AttributeError):
            method = None
        recorder.event("http-status", method=method, status=response.status_code)

    async with httpx2.AsyncClient(timeout=timeout, event_hooks={"response": [record_status]}) as http:
        async with RecordingTransport(streamable_http_client(url, http_client=http), recorder) as streams:
            yield streams


def _leaves(group: BaseExceptionGroup) -> list[BaseException]:
    leaves: list[BaseException] = []
    for error in group.exceptions:
        leaves.extend(_leaves(error) if isinstance(error, BaseExceptionGroup) else [error])
    return leaves


@asynccontextmanager
async def open_session(transport: AbstractAsyncContextManager[Any]) -> AsyncIterator[ClientSession]:
    """Open a `ClientSession` without any handshake. `negotiate()` picks the era.

    The SDK's task groups wrap an error raised inside the block in exception
    groups. When there's exactly one underlying error, it's re-raised as is,
    so `except DowngradeRefusedError` works.
    """
    try:
        async with transport as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream, client_info=CLIENT_INFO) as session:
                yield session
    except BaseExceptionGroup as group:
        leaves = _leaves(group)
        if len(leaves) == 1:
            raise leaves[0] from None
        raise


# --- Negotiation policy ------------------------------------------------------


class NegotiationError(Exception):
    """The client couldn't settle on a protocol revision it's allowed to use."""


class DowngradeRefusedError(NegotiationError):
    """The peer looks legacy, but this client isn't allowed to fall back."""


class NoMutualVersionError(NegotiationError):
    """The peer is modern, but it shares no modern version with this client."""


class ModernPeerError(NegotiationError):
    """The peer answered with a recognized modern error, so falling back won't help."""


class PermissionDeniedError(NegotiationError):
    """The peer refused on permissions or auth. That says nothing about its era."""


class PeerUnavailableError(NegotiationError):
    """The peer never gave a usable answer, even after any fallback."""


class SilentDowngradeError(NegotiationError):
    """The trace doesn't prove that the required modern revision ran."""


@dataclass(frozen=True)
class Negotiated:
    era: Era
    version: str
    evidence: str


def _supported_versions(error: MCPError) -> list[str] | None:
    """The `supported` list from a -32022 error, or None if the data isn't the spec shape."""
    try:
        return types.UnsupportedProtocolVersionErrorData.model_validate(error.error.data).supported
    except ValidationError:
        return None


def _mutual(versions: Collection[str]) -> list[str]:
    return [version for version in MODERN_PROTOCOL_VERSIONS if version in versions]


def _refuse_on_auth(
    error: MCPError, recorder: TraceRecorder, method: str, transport: str, permission_codes: Collection[int]
) -> None:
    status = recorder.last_status(method) if transport == "http" else None
    if status in AUTH_STATUSES:
        raise PermissionDeniedError(f"{method} was refused with HTTP {status}; auth never selects an era") from error
    if error.code in permission_codes:
        raise PermissionDeniedError(f"{method} was refused with {error.code}: {error.message}") from error
    if status is not None and (status >= 500 or status in {405} or 300 <= status < 400):
        raise PeerUnavailableError(f"{method} failed with HTTP {status}, which isn't era evidence") from error


async def negotiate(
    session: ClientSession,
    recorder: TraceRecorder,
    *,
    allow_legacy: bool = False,
    probe_timeout: float = 10.0,
    handshake_timeout: float = 10.0,
    first_version: str = LATEST_MODERN_VERSION,
    permission_codes: Collection[int] = frozenset({PERMISSION_DENIED}),
    transport: Literal["stdio", "http"] = "stdio",
) -> Negotiated:
    """Probe `server/discover`, then adopt a modern version or fall back on purpose.

    - A DiscoverResult with a mutual version: modern.
    - -32022 with a mutual version: retry once at that version. Never fall back.
    - -32020 or -32021: the peer is modern; raise instead of falling back.
    - A permission or auth error: raise. It isn't era evidence.
    - Any other error, a reply that isn't a DiscoverResult, or (on stdio) no
      reply within `probe_timeout`: the peer is a legacy candidate. Fall back
      to `initialize` only when `allow_legacy` is true.
    """
    version = first_version
    for attempt in (1, 2):
        recorder.event("probe", version=version, attempt=attempt)
        try:
            with anyio.fail_after(probe_timeout):
                raw = await session.send_discover(version)
        except TimeoutError:
            reason = f"no reply to server/discover within {probe_timeout:g}s"
            if transport == "http":
                raise PeerUnavailableError(f"{reason}; on HTTP, silence is an outage, not era evidence") from None
            recorder.event("probe-timeout", seconds=probe_timeout)
            return await _fall_back(session, recorder, reason, allow_legacy, handshake_timeout, permission_codes, transport)
        except MCPError as error:
            _refuse_on_auth(error, recorder, "server/discover", transport, permission_codes)
            if transport == "stdio" and not recorder.answered("server/discover"):
                if error.code == types.REQUEST_TIMEOUT:
                    reason = "server/discover timed out"
                    return await _fall_back(
                        session, recorder, reason, allow_legacy, handshake_timeout, permission_codes, transport
                    )
                raise PeerUnavailableError(f"the peer closed before answering: {error.message}") from error
            if error.code == types.UNSUPPORTED_PROTOCOL_VERSION:
                supported = _supported_versions(error)
                if supported is not None:
                    mutual = _mutual(supported)
                    if mutual and attempt == 1:
                        version = mutual[-1]
                        recorder.event("retry", version=version, supported=supported)
                        continue
                    raise NoMutualVersionError(
                        f"the peer supports {supported}; this client speaks {list(MODERN_PROTOCOL_VERSIONS)}. "
                        "It's a modern peer, so there's no fallback to initialize."
                    ) from error
            elif error.code in OTHER_MODERN_ERRORS:
                raise ModernPeerError(f"the peer is modern and refused the probe: {error.code} {error.message}") from error
            reason = f"server/discover failed with {error.code} ({error.message})"
            return await _fall_back(session, recorder, reason, allow_legacy, handshake_timeout, permission_codes, transport)

        try:
            result = types.DiscoverResult.model_validate(raw)
        except ValidationError:
            reason = "server/discover returned a result that isn't a DiscoverResult"
            return await _fall_back(session, recorder, reason, allow_legacy, handshake_timeout, permission_codes, transport)
        if not _mutual(result.supported_versions):
            if any(v in HANDSHAKE_PROTOCOL_VERSIONS for v in result.supported_versions):
                reason = f"server/discover advertised only handshake versions {result.supported_versions}"
                return await _fall_back(
                    session, recorder, reason, allow_legacy, handshake_timeout, permission_codes, transport
                )
            raise NoMutualVersionError(f"the peer supports {result.supported_versions}; no mutual modern version")
        session.adopt(result)
        negotiated = Negotiated("modern", session.protocol_version or version, "server/discover returned a DiscoverResult")
        recorder.event("negotiated", era=negotiated.era, version=negotiated.version)
        return negotiated
    raise AssertionError("unreachable")


async def _fall_back(
    session: ClientSession,
    recorder: TraceRecorder,
    reason: str,
    allow_legacy: bool,
    handshake_timeout: float,
    permission_codes: Collection[int],
    transport: str,
) -> Negotiated:
    if not allow_legacy:
        recorder.event("refused-fallback", reason=reason)
        raise DowngradeRefusedError(
            f"{reason}. The peer may be a 2025-11-25 server, but this client requires "
            f"{LATEST_MODERN_VERSION} and won't fall back to initialize."
        )
    recorder.event("fallback", reason=reason)
    try:
        with anyio.fail_after(handshake_timeout):
            result = await session.initialize()
    except TimeoutError:
        raise PeerUnavailableError(f"{reason}, and initialize got no reply within {handshake_timeout:g}s") from None
    except MCPError as error:
        _refuse_on_auth(error, recorder, "initialize", transport, permission_codes)
        if error.code == types.UNSUPPORTED_PROTOCOL_VERSION:
            raise ModernPeerError(
                f"{reason}, but initialize was refused with -32022, so the peer is modern. "
                "If it was still starting, raise the probe timeout."
            ) from error
        raise PeerUnavailableError(f"{reason}, and initialize failed with {error.code} ({error.message})") from error
    except RuntimeError as error:
        raise PeerUnavailableError(f"{reason}, and initialize returned an unusable version: {error}") from error
    negotiated = Negotiated("legacy", result.protocol_version, reason)
    recorder.event("negotiated", era=negotiated.era, version=negotiated.version)
    return negotiated


# --- Proving which revision ran ----------------------------------------------


@dataclass(frozen=True)
class Proof:
    era: Literal["modern", "legacy", "unproven", "conflict"]
    version: str | None
    detail: str


def prove_revision(records: list[dict[str, Any]]) -> Proof:
    """Decide from the wire alone which protocol revision a trace used.

    - Legacy: an `initialize` request got a result, and nothing was discovered.
    - Modern: a `server/discover` request got a DiscoverResult, nothing was
      initialized, and every later request carried the same `_meta` version.
    - Unproven: requests were answered, but neither handshake nor discovery
      succeeded. That's what a pinned client talking to a lax old server looks like.
    """
    requests: dict[Any, dict[str, Any]] = {}
    replies: dict[Any, dict[str, Any]] = {}
    order: list[Any] = []
    for record in records:
        message = record.get("message")
        if not message or "id" not in message:
            continue
        if record["dir"] == "client->server" and "method" in message:
            requests[message["id"]] = message
            order.append(message["id"])
        elif record["dir"] == "server->client" and ("result" in message or "error" in message):
            replies[message["id"]] = message

    def succeeded(request_id: Any) -> dict[str, Any] | None:
        return replies.get(request_id, {}).get("result")

    initialized = [i for i in order if requests[i]["method"] == "initialize" and succeeded(i) is not None]
    discovered = [
        i for i in order
        if requests[i]["method"] == "server/discover" and "supportedVersions" in (succeeded(i) or {})
    ]
    if initialized and discovered:
        return Proof("conflict", None, "both initialize and server/discover succeeded")
    if initialized:
        version = succeeded(initialized[-1])["protocolVersion"]  # type: ignore[index]
        return Proof("legacy", version, f"initialize negotiated {version}")
    if discovered:
        later = [
            requests[i] for i in order[order.index(discovered[-1]) + 1:] if requests[i]["method"] != "server/discover"
        ]
        stamped = {((r.get("params") or {}).get("_meta") or {}).get(types.PROTOCOL_VERSION_META_KEY) for r in later}
        probe = requests[discovered[-1]]
        probe_version = ((probe.get("params") or {}).get("_meta") or {}).get(types.PROTOCOL_VERSION_META_KEY)
        if not later:
            return Proof("modern", probe_version, "server/discover succeeded; no later requests")
        if len(stamped) == 1 and None not in stamped:
            version = stamped.pop()
            return Proof("modern", version, f"server/discover succeeded and every later request carried {version}")
        return Proof("conflict", None, f"later requests carried mixed versions: {sorted(map(str, stamped))}")
    if any(i in replies for i in order):
        return Proof("unproven", None, "requests were answered, but no handshake or discovery succeeded")
    return Proof("unproven", None, "the peer never answered")


def require_modern(records: list[dict[str, Any]], version: str = LATEST_MODERN_VERSION) -> Proof:
    """Fail unless the trace proves `version` ran. Use it as a CI guard."""
    proof = prove_revision(records)
    if proof.era != "modern" or proof.version != version:
        raise SilentDowngradeError(f"expected {version} on the wire, but the trace shows {proof.era}: {proof.detail}")
    return proof


# --- Unsupported is not a failure ---------------------------------------------


@dataclass(frozen=True)
class Outcome:
    status: Literal["ok", "unsupported", "failed"]
    detail: str
    structured: dict[str, Any] | None = None


async def try_tool(session: ClientSession, name: str, arguments: dict[str, Any]) -> Outcome:
    """Call a tool, reporting a missing capability or tool as unsupported, not failed."""
    capabilities = session.server_capabilities
    if capabilities is None or capabilities.tools is None:
        return Outcome("unsupported", "the peer doesn't advertise the tools capability")
    listed = await session.list_tools()
    if name not in {tool.name for tool in listed.tools}:
        return Outcome("unsupported", f"the peer doesn't list a tool named {name!r}")
    try:
        result = await session.call_tool(name, arguments)
    except MCPError as error:
        return Outcome("failed", f"JSON-RPC error {error.code}: {error.message}")
    except RuntimeError as error:  # the SDK's output-schema check
        return Outcome("failed", str(error))
    if not isinstance(result, types.CallToolResult):
        return Outcome("failed", f"unexpected result type {type(result).__name__}")
    if result.is_error:
        return Outcome("failed", "the tool reported an error")
    return Outcome("ok", "structured content matched the output schema", result.structured_content)


async def try_resources(session: ClientSession) -> Outcome:
    """List resources, or report unsupported without sending anything."""
    capabilities = session.server_capabilities
    if capabilities is None or capabilities.resources is None:
        return Outcome("unsupported", "the peer doesn't advertise the resources capability")
    try:
        listed = await session.list_resources()
    except MCPError as error:
        return Outcome("failed", f"JSON-RPC error {error.code}: {error.message}")
    return Outcome("ok", f"{len(listed.resources)} resources")


# --- Command line -------------------------------------------------------------

PEERS: dict[str, tuple[str, ...]] = {
    "modern": ("modern_peer.py",),
    "legacy": ("legacy_peer.py",),
    "legacy-silent": ("legacy_peer.py", "--discover-error", "silent"),
    "broken": ("broken_peer.py",),
    "garbage": ("broken_peer.py", "--mode", "garbage"),
    "guarded": ("auth_error_peer.py", "--guard-discover"),
}


async def exercise(session: ClientSession) -> tuple[Outcome, Outcome]:
    return await try_tool(session, "get_forecast", {"city": "Seattle"}), await try_resources(session)


async def run_once(peer: str, *, allow_legacy: bool, probe_timeout: float, trace: Path | None) -> int:
    recorder = TraceRecorder()
    exit_code = 0
    try:
        async with open_session(stdio_transport(peer_parameters(*PEERS[peer]), recorder)) as session:
            negotiated = await negotiate(
                session, recorder, allow_legacy=allow_legacy, probe_timeout=probe_timeout, handshake_timeout=probe_timeout
            )
            print(f"Negotiated: {negotiated.era} {negotiated.version} ({negotiated.evidence})")
            tool, resources = await exercise(session)
            print(f"get_forecast: {tool.status} - {tool.detail} {tool.structured or ''}".rstrip())
            print(f"resources/list: {resources.status} - {resources.detail}")
    except NegotiationError as error:
        print(f"{type(error).__name__}: {error}")
        exit_code = 1
    proof = prove_revision(recorder.records)
    print(f"Trace proves: {' '.join(filter(None, (proof.era, proof.version)))} ({proof.detail})")
    if trace is not None:
        recorder.write(trace)
        print(f"Wrote {len(recorder.records)} records to {trace}")
    return exit_code


async def capture_before(errlog: IO[str]) -> TraceRecorder:
    """The 2025-11-25 way: explicit transport, explicit session, explicit initialize()."""
    recorder = TraceRecorder()
    async with open_session(stdio_transport(peer_parameters("modern_peer.py"), recorder, errlog)) as session:
        result = await session.initialize()
        recorder.event("negotiated", era="legacy", version=result.protocol_version)
        await exercise(session)
    return recorder


async def capture_after(errlog: IO[str]) -> TraceRecorder:
    """The 2026-07-28 way: probe server/discover and refuse to downgrade."""
    recorder = TraceRecorder()
    async with open_session(stdio_transport(peer_parameters("modern_peer.py"), recorder, errlog)) as session:
        await negotiate(session, recorder)
        await exercise(session)
    return recorder


async def capture_fallback(errlog: IO[str]) -> TraceRecorder:
    """A dual-era client meeting an old server, with fallback explicitly allowed."""
    recorder = TraceRecorder()
    async with open_session(stdio_transport(peer_parameters("legacy_peer.py"), recorder, errlog)) as session:
        await negotiate(session, recorder, allow_legacy=True)
        await exercise(session)
    return recorder


CAPTURES = {
    "before-2025-11-25.jsonl": capture_before,
    "after-2026-07-28.jsonl": capture_after,
    "fallback-legacy-peer.jsonl": capture_fallback,
}


async def record_traces() -> int:
    with open(os.devnull, "w") as errlog:
        for name, capture in CAPTURES.items():
            recorder = await capture(errlog)
            recorder.write(TRACES / name)
            proof = prove_revision(recorder.records)
            print(f"{name}: {len(recorder.records)} records, proves {proof.era} {proof.version}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--peer", choices=sorted(PEERS), default="modern")
    parser.add_argument("--allow-legacy", action="store_true", help="Permit a fallback to the initialize handshake.")
    parser.add_argument(
        "--probe-timeout",
        type=float,
        default=10.0,
        help="Seconds to wait for server/discover, including the peer's start-up time.",
    )
    parser.add_argument("--trace", type=Path, help="Write the JSON Lines trace to this file.")
    parser.add_argument("--record-traces", action="store_true", help="Rewrite the committed traces/ files.")
    options = parser.parse_args()
    if options.record_traces:
        raise SystemExit(asyncio.run(record_traces()))
    raise SystemExit(
        asyncio.run(
            run_once(
                options.peer,
                allow_legacy=options.allow_legacy,
                probe_timeout=options.probe_timeout,
                trace=options.trace,
            )
        )
    )


if __name__ == "__main__":
    main()
