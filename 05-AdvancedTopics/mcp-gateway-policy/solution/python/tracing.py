"""Small W3C Trace Context and Baggage helpers, plus an in-memory span log.

The lab records spans in memory so tests can assert on them without an
exporter. In production, use the OpenTelemetry SDK and an exporter instead.
"""

from __future__ import annotations

import re
import secrets
import threading
from dataclasses import dataclass

# W3C Trace Context version 00: version-traceid-parentid-flags, lowercase hex.
_TRACEPARENT = re.compile(r"00-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})")


@dataclass(frozen=True)
class SpanContext:
    trace_id: str
    span_id: str
    flags: str = "01"

    def traceparent(self) -> str:
        return f"00-{self.trace_id}-{self.span_id}-{self.flags}"


def parse_traceparent(value: object) -> SpanContext | None:
    """Return the parent context, or None when the value isn't valid version-00 traceparent."""
    if not isinstance(value, str):
        return None
    match = _TRACEPARENT.fullmatch(value)
    if match is None:
        return None
    trace_id, span_id, flags = match.groups()
    if trace_id == "0" * 32 or span_id == "0" * 16:
        return None
    return SpanContext(trace_id, span_id, flags)


def child_of(parent: SpanContext | None) -> SpanContext:
    """Start a span under `parent`, or a new trace when there's no valid parent."""
    if parent is None:
        return SpanContext(secrets.token_hex(16), secrets.token_hex(8))
    return SpanContext(parent.trace_id, secrets.token_hex(8), parent.flags)


def filter_baggage(value: object, allowed: frozenset[str]) -> str | None:
    """Keep only allowlisted W3C Baggage members, so unknown or sensitive keys never leave."""
    if not isinstance(value, str):
        return None
    kept = []
    for member in value.split(","):
        member = member.split(";", 1)[0].strip()
        key, separator, _ = member.partition("=")
        if separator and key.strip() in allowed:
            kept.append(member)
    return ",".join(kept) or None


@dataclass(frozen=True)
class Span:
    service: str
    name: str
    trace_id: str
    span_id: str
    parent_id: str | None


class SpanLog:
    """Thread-safe span recorder. It never stores baggage."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._spans: list[Span] = []

    def record(self, service: str, name: str, span: SpanContext, parent: SpanContext | None) -> None:
        with self._lock:
            self._spans.append(Span(service, name, span.trace_id, span.span_id, parent.span_id if parent else None))

    def spans(self) -> list[Span]:
        with self._lock:
            return list(self._spans)
