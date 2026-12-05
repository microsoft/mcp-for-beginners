// The MCP server behind the gateway. It re-checks scopes, so a request that
// slips past the gateway still can't do more than its token allows.
import {
  BAGGAGE_META_KEY,
  McpServer,
  requireScopes,
  TRACEPARENT_META_KEY,
  TRACESTATE_META_KEY,
  type AuthInfo
} from "@modelcontextprotocol/server";
import * as z from "zod/v4";

import { childOf, filterBaggage, formatTraceparent, parseTraceparent, type SpanLog } from "./tracing.js";

export const REGIONS = ["north", "south", "east", "west"] as const;
export type Region = (typeof REGIONS)[number];
export const SUMMARIES: Readonly<Record<Region, string>> = {
  north: "Cold and clear",
  south: "Warm, light wind",
  east: "Showers",
  west: "Fog until noon"
};
// Only these baggage keys may leave the server. Everything else, including user details, is dropped.
export const BAGGAGE_ALLOWLIST: ReadonlySet<string> = new Set(["tenant"]);
// The server's own credential for the provider. The user's token never goes downstream.
export const PROVIDER_CREDENTIAL = "Bearer local-provider-service-key";

// `region` is non-secret, so the server may ask clients to copy it into Mcp-Param-Region.
export const forecastInput = z.object({
  region: z.enum(REGIONS).describe("Forecast region.").meta({ "x-mcp-header": "Region" })
});
export const bookingInput = z.object({
  operation_key: z.string().regex(/^[A-Za-z0-9_-]{16,64}$/).describe("Client-generated key. Reuse it for every retry."),
  region: z.enum(REGIONS),
  slot: z.string().regex(/^([01][0-9]|2[0-3]):[0-5][0-9]$/).describe("Start time as HH:MM.")
});
export const TOOL_INPUTS = { get_forecast: forecastInput, book_slot: bookingInput } as const;

export interface ProviderRequest {
  region: string;
  authorization: string | null;
  traceparent: string | null;
  tracestate: string | null;
  baggage: string | null;
}

/** Stands in for a downstream weather API. It records what each hop sent it. */
export class ProviderStub {
  readonly requests: ProviderRequest[] = [];

  constructor(private readonly spans: SpanLog) {}

  forecast(region: Region, headers: Headers): string {
    const seen: ProviderRequest = {
      region,
      authorization: headers.get("authorization"),
      traceparent: headers.get("traceparent"),
      tracestate: headers.get("tracestate"),
      baggage: headers.get("baggage")
    };
    this.requests.push(seen);
    if (seen.authorization !== PROVIDER_CREDENTIAL) throw new Error("The provider refused the credential");
    const parent = parseTraceparent(seen.traceparent);
    this.spans.record("provider", `GET /forecast/${region}`, childOf(parent), parent);
    return SUMMARIES[region];
  }
}

export interface Booking {
  booking_id: string;
  region: Region;
  slot: string;
  replayed: boolean;
}

/** Idempotent bookings keyed by caller and operation key. Production code uses a database. */
export class BookingStore {
  sideEffects = 0;
  private readonly bookings = new Map<string, Omit<Booking, "replayed">>();

  book(caller: string, operationKey: string, region: Region, slot: string): Booking {
    const key = JSON.stringify([caller, operationKey]);
    const existing = this.bookings.get(key);
    if (existing) {
      if (existing.region !== region || existing.slot !== slot) {
        throw new Error("operation_key was already used for a different booking");
      }
      return { ...existing, replayed: true };
    }
    this.sideEffects++;
    const booking = { booking_id: `bk-${this.sideEffects}`, region, slot };
    this.bookings.set(key, booking);
    return { ...booking, replayed: false };
  }
}

export interface ServerDeps {
  provider: ProviderStub;
  store: BookingStore;
  spans: SpanLog;
}

/** Build one server per request. `authInfo` comes from the verified token, never from headers. */
export function buildServer(authInfo: AuthInfo | undefined, deps: ServerDeps): McpServer {
  const server = new McpServer(
    { name: "forecast-and-booking", version: "1.0.0" },
    { supportedProtocolVersions: ["2026-07-28"] }
  );

  server.registerTool(
    "get_forecast",
    {
      description: "Get today's forecast for a region. Needs forecast:read.",
      inputSchema: forecastInput,
      scopeChallenge: requireScopes("forecast:read"),
      annotations: { readOnlyHint: true, openWorldHint: true }
    },
    async ({ region }, ctx) => {
      const meta: Record<string, unknown> = ctx.mcpReq._meta ?? {};
      const parent = parseTraceparent(meta[TRACEPARENT_META_KEY]);
      const span = childOf(parent);
      deps.spans.record("server", "tools/call get_forecast", span, parent);
      const headers = new Headers({ authorization: PROVIDER_CREDENTIAL, traceparent: formatTraceparent(span) });
      if (parent && typeof meta[TRACESTATE_META_KEY] === "string") {
        headers.set("tracestate", meta[TRACESTATE_META_KEY]);
      }
      const baggage = filterBaggage(meta[BAGGAGE_META_KEY], BAGGAGE_ALLOWLIST);
      if (baggage) headers.set("baggage", baggage);
      const summary = deps.provider.forecast(region, headers);
      return {
        content: [{ type: "text", text: summary }],
        structuredContent: { region, summary, trace_id: span.traceId }
      };
    }
  );

  server.registerTool(
    "book_slot",
    {
      description: "Book a maintenance slot. Needs slots:book. Reuse operation_key when you retry.",
      inputSchema: bookingInput,
      scopeChallenge: requireScopes("slots:book"),
      annotations: { readOnlyHint: false, idempotentHint: true, openWorldHint: false }
    },
    async ({ operation_key, region, slot }) => {
      const caller = String(authInfo?.extra?.subject ?? authInfo?.clientId ?? "");
      try {
        const booking = deps.store.book(caller, operation_key, region, slot);
        return {
          content: [{ type: "text", text: JSON.stringify(booking) }],
          structuredContent: { ...booking, booked_for: caller }
        };
      } catch (error) {
        return { content: [{ type: "text", text: (error as Error).message }], isError: true };
      }
    }
  );

  return server;
}
