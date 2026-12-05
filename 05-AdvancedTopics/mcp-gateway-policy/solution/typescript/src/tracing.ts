// Minimal W3C Trace Context and Baggage helpers. Production code uses OpenTelemetry.
import { randomBytes } from "node:crypto";

export interface SpanContext {
  traceId: string;
  spanId: string;
  flags: string;
}

export interface Span {
  service: string;
  name: string;
  traceId: string;
  spanId: string;
  parentSpanId?: string;
}

const TRACEPARENT = /^00-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})$/;

/** Parse a version-00 `traceparent`. Anything malformed or all-zero returns undefined. */
export function parseTraceparent(value: unknown): SpanContext | undefined {
  if (typeof value !== "string") return undefined;
  const match = TRACEPARENT.exec(value);
  if (!match || /^0+$/.test(match[1]!) || /^0+$/.test(match[2]!)) return undefined;
  return { traceId: match[1]!, spanId: match[2]!, flags: match[3]! };
}

export function formatTraceparent(span: SpanContext): string {
  return `00-${span.traceId}-${span.spanId}-${span.flags}`;
}

/** Start a child span: same trace ID, new span ID. With no parent, start a new trace. */
export function childOf(parent: SpanContext | undefined): SpanContext {
  return {
    traceId: parent?.traceId ?? randomBytes(16).toString("hex"),
    spanId: randomBytes(8).toString("hex"),
    flags: parent?.flags ?? "01"
  };
}

/** Keep only allowlisted W3C Baggage members, so unknown or sensitive keys never leave. */
export function filterBaggage(value: unknown, allowed: ReadonlySet<string>): string | undefined {
  if (typeof value !== "string") return undefined;
  const kept = value
    .split(",")
    .map((member) => member.split(";")[0]!.trim())
    .filter((member) => member.includes("=") && allowed.has(member.split("=")[0]!.trim()));
  return kept.length > 0 ? kept.join(",") : undefined;
}

export class SpanLog {
  readonly spans: Span[] = [];

  record(service: string, name: string, span: SpanContext, parent: SpanContext | undefined): void {
    this.spans.push({ service, name, traceId: span.traceId, spanId: span.spanId, parentSpanId: parent?.spanId });
  }
}
