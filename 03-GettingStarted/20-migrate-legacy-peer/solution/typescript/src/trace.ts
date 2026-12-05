/**
 * Record what actually crossed the wire, then decide from the trace alone
 * which protocol revision ran. The SDK's own `getProtocolEra()` tells you what
 * the client believes; the trace is the evidence.
 */
import type { FetchLike, JSONRPCMessage, Transport } from '@modelcontextprotocol/client';

export const MODERN = '2026-07-28';
export const LEGACY = '2025-11-25';
export const PROTOCOL_VERSION_KEY = 'io.modelcontextprotocol/protocolVersion';

export type Direction = 'client->server' | 'server->client';

/** A loose read-only view of a JSON-RPC message, enough to inspect a trace. */
export interface WireMessage {
    readonly id?: string | number | null;
    readonly method?: string;
    readonly params?: { readonly _meta?: Readonly<Record<string, unknown>> } & Readonly<Record<string, unknown>>;
    readonly result?: Readonly<Record<string, unknown>>;
    readonly error?: { readonly code: number; readonly message: string; readonly data?: unknown };
}

export interface WireRecord {
    readonly dir: Direction;
    readonly message: WireMessage;
}

export class WireTrace {
    readonly records: WireRecord[] = [];

    add(dir: Direction, message: JSONRPCMessage | WireMessage): void {
        // Copy, so a later mutation by the SDK can't rewrite history.
        this.records.push({ dir, message: structuredClone(message) as WireMessage });
    }

    /** Methods of every request and notification the client sent, in order. */
    sentMethods(): string[] {
        return this.records.flatMap(record =>
            record.dir === 'client->server' && record.message.method !== undefined ? [record.message.method] : []
        );
    }

    /** The reply to the first request with `method`, if the peer sent one. */
    replyTo(method: string): WireMessage | undefined {
        const request = this.records.find(record => record.dir === 'client->server' && record.message.method === method);
        if (request === undefined || request.message.id === undefined) {
            return undefined;
        }
        return this.records.find(
            record => record.dir === 'server->client' && record.message.method === undefined && record.message.id === request.message.id
        )?.message;
    }
}

/**
 * Record every message a transport sends and receives. It patches the
 * instance, not the class, so the SDK still sees the transport's real class.
 * That matters on stdio: the SDK probes on a sibling process only for the base
 * `StdioClientTransport` class.
 */
export function recordTransport(transport: Transport, trace = new WireTrace()): WireTrace {
    const send = transport.send.bind(transport);
    transport.send = async (message, options) => {
        trace.add('client->server', message);
        return send(message, options);
    };

    // The SDK chains `onmessage` handlers: it reads the current one and calls
    // it from the next. The depth counter records each inbound message once,
    // however deep the chain goes.
    type Handler = NonNullable<Transport['onmessage']>;
    let depth = 0;
    const wrap =
        (inner: Handler): Handler =>
        (message, extra) => {
            if (depth === 0) {
                trace.add('server->client', message);
            }
            depth++;
            try {
                inner(message, extra);
            } finally {
                depth--;
            }
        };
    let handler = transport.onmessage;
    Object.defineProperty(transport, 'onmessage', {
        configurable: true,
        enumerable: true,
        get: () => (handler === undefined ? undefined : wrap(handler)),
        set: (next: Transport['onmessage']) => {
            handler = next;
        }
    });
    return trace;
}

export interface HttpExchange {
    readonly httpMethod: string;
    readonly rpcMethod?: string;
    readonly status: number;
}

/**
 * A `fetch` for `StreamableHTTPClientTransport` that records each JSON-RPC
 * message and HTTP status. `stub` can answer a JSON-RPC method without
 * contacting the peer, to simulate a status the frozen peer doesn't send.
 */
export function recordingFetch(
    trace: WireTrace,
    stub?: (rpcMethod: string, init: RequestInit | undefined) => Promise<Response> | Response | undefined
): { fetch: FetchLike; exchanges: HttpExchange[] } {
    const exchanges: HttpExchange[] = [];
    const recorder: FetchLike = async (url, init) => {
        const sent: unknown = typeof init?.body === 'string' ? JSON.parse(init.body) : undefined;
        const messages = (sent === undefined ? [] : Array.isArray(sent) ? sent : [sent]) as WireMessage[];
        for (const message of messages) {
            trace.add('client->server', message);
        }
        const rpcMethod = messages.find(message => message.method !== undefined)?.method;
        const response = (rpcMethod === undefined ? undefined : await stub?.(rpcMethod, init)) ?? (await fetch(url, init));
        exchanges.push({ httpMethod: init?.method ?? 'GET', status: response.status, ...(rpcMethod === undefined ? {} : { rpcMethod }) });
        if (response.ok && response.headers.get('content-type')?.includes('application/json') === true) {
            const received: unknown = await response.clone().json();
            for (const message of (Array.isArray(received) ? received : [received]) as WireMessage[]) {
                trace.add('server->client', message);
            }
        }
        return response;
    };
    return { fetch: recorder, exchanges };
}

export interface Proof {
    readonly era: 'modern' | 'legacy' | 'unproven' | 'conflict';
    readonly version?: string;
    readonly detail: string;
}

function protocolVersionOf(message: WireMessage): unknown {
    return message.params?._meta?.[PROTOCOL_VERSION_KEY];
}

/**
 * Decide from the wire alone which revision a trace used. It's a port of
 * `prove_revision` in `../python/probe_client.py`:
 *
 * - Legacy: an `initialize` request got a result.
 * - Modern: a `server/discover` request got a result with `supportedVersions`,
 *   nothing was initialized, and every later request carried the same
 *   `_meta` protocol version.
 * - Unproven: requests were answered, but neither handshake nor discovery
 *   succeeded on this wire.
 */
export function proveRevision(records: readonly WireRecord[]): Proof {
    const requests = new Map<string, WireMessage>();
    const replies = new Map<string, WireMessage>();
    const order: string[] = [];
    for (const { dir, message } of records) {
        if (message.id === undefined || message.id === null) {
            continue;
        }
        const key = JSON.stringify(message.id);
        if (dir === 'client->server' && message.method !== undefined) {
            requests.set(key, message);
            order.push(key);
        } else if (dir === 'server->client' && (message.result !== undefined || message.error !== undefined)) {
            replies.set(key, message);
        }
    }
    const succeeded = (key: string): Readonly<Record<string, unknown>> | undefined => replies.get(key)?.result;
    const methodOf = (key: string): string | undefined => requests.get(key)?.method;

    const initialized = order.filter(key => methodOf(key) === 'initialize' && succeeded(key) !== undefined);
    const discovered = order.filter(key => methodOf(key) === 'server/discover' && Array.isArray(succeeded(key)?.supportedVersions));
    const lastInitialized = initialized.at(-1);
    const lastDiscovered = discovered.at(-1);

    if (lastInitialized !== undefined && lastDiscovered !== undefined) {
        return { era: 'conflict', detail: 'both initialize and server/discover succeeded' };
    }
    if (lastInitialized !== undefined) {
        const version = String(succeeded(lastInitialized)?.protocolVersion);
        return { era: 'legacy', version, detail: `initialize negotiated ${version}` };
    }
    if (lastDiscovered !== undefined) {
        const later = order.slice(order.indexOf(lastDiscovered) + 1).filter(key => methodOf(key) !== 'server/discover');
        const stamped = new Set(later.map(key => protocolVersionOf(requests.get(key)!)));
        const probeVersion = protocolVersionOf(requests.get(lastDiscovered)!);
        if (later.length === 0) {
            return { era: 'modern', version: String(probeVersion), detail: 'server/discover succeeded; no later requests' };
        }
        const [only] = stamped;
        if (stamped.size === 1 && typeof only === 'string') {
            return { era: 'modern', version: only, detail: `server/discover succeeded and every later request carried ${only}` };
        }
        return { era: 'conflict', detail: `later requests carried mixed versions: ${[...stamped].map(String).join(', ')}` };
    }
    if (order.some(key => replies.has(key))) {
        return { era: 'unproven', detail: 'requests were answered, but no handshake or discovery succeeded on this wire' };
    }
    return { era: 'unproven', detail: 'the peer never answered' };
}

export class SilentDowngradeError extends Error {
    override readonly name = 'SilentDowngradeError';
}

/** Fail unless the trace proves `version` ran. Use it as a CI guard. */
export function requireModern(records: readonly WireRecord[], version = MODERN): Proof {
    const proof = proveRevision(records);
    if (proof.era !== 'modern' || proof.version !== version) {
        throw new SilentDowngradeError(`expected ${version} on the wire, but the trace shows ${proof.era}: ${proof.detail}`);
    }
    return proof;
}
