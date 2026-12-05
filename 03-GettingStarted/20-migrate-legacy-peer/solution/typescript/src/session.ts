/**
 * Connect a recorded client to a frozen peer, run a body, and always close.
 * A failed `connect()` doesn't throw here: it's part of what the tests check,
 * so it comes back as `connectError` next to the trace.
 */
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import type { Client, VersionNegotiationMode } from '@modelcontextprotocol/client';

import { labClient, startHttpPeer, stdioTransport } from './peers.js';
import type { ProbePlacement, StdioPeerScript } from './peers.js';
import { refusePermissionFallback } from './policy.js';
import { recordingFetch, recordTransport, WireTrace } from './trace.js';
import type { HttpExchange } from './trace.js';

export interface PeerRun {
    readonly client: Client;
    readonly trace: WireTrace;
    /** `undefined` when `connect()` succeeded. */
    readonly connectError: unknown;
    readonly connectMs: number;
}

export interface HttpPeerRun extends PeerRun {
    readonly exchanges: readonly HttpExchange[];
}

export interface StdioRunOptions {
    readonly args?: readonly string[];
    readonly env?: Record<string, string>;
    /** Leave undefined for the SDK default, `'legacy'`. */
    readonly mode?: VersionNegotiationMode;
    /** Defaults to `'in-place'`, so the probe shows up in the trace. */
    readonly probe?: ProbePlacement;
    readonly probeTimeoutMs?: number;
    /** Timeout for requests after the probe, including `initialize`. */
    readonly requestTimeoutMs?: number;
    readonly refusePermissionFallback?: boolean;
}

async function connectAndRun<R extends PeerRun, T>(
    client: Client,
    connect: () => Promise<void>,
    makeRun: (connectError: unknown, connectMs: number) => R,
    body: (run: R) => Promise<T>
): Promise<T> {
    const started = performance.now();
    let connectError: unknown;
    try {
        await connect();
    } catch (error) {
        connectError = error ?? new Error('connect() rejected without a reason');
    }
    try {
        return await body(makeRun(connectError, performance.now() - started));
    } finally {
        await client.close().catch(() => {});
    }
}

export async function withStdioPeer<T>(
    script: StdioPeerScript,
    options: StdioRunOptions,
    body: (run: PeerRun) => Promise<T>
): Promise<T> {
    const transport = stdioTransport(script, {
        ...(options.args === undefined ? {} : { args: options.args }),
        ...(options.env === undefined ? {} : { env: options.env }),
        probe: options.probe ?? 'in-place'
    });
    const trace = recordTransport(transport);
    if (options.refusePermissionFallback === true) {
        refusePermissionFallback(transport, trace);
    }
    const client = labClient(options.mode, options.probeTimeoutMs);
    return connectAndRun(
        client,
        () => client.connect(transport, { timeout: options.requestTimeoutMs ?? 5_000 }),
        (connectError, connectMs) => ({ client, trace, connectError, connectMs }),
        body
    );
}

export interface HttpRunOptions {
    readonly mode?: VersionNegotiationMode;
    readonly probeTimeoutMs?: number;
    /** Answer a JSON-RPC method locally instead of asking the peer. */
    readonly stub?: (rpcMethod: string, init: RequestInit | undefined) => Promise<Response> | Response | undefined;
}

export async function withHttpPeer<T>(
    discoverStatus: 400 | 401 | 403,
    options: HttpRunOptions,
    body: (run: HttpPeerRun) => Promise<T>
): Promise<T> {
    const peer = await startHttpPeer(discoverStatus);
    try {
        const trace = new WireTrace();
        const { fetch, exchanges } = recordingFetch(trace, options.stub);
        const transport = new StreamableHTTPClientTransport(peer.url, { fetch });
        const client = labClient(options.mode, options.probeTimeoutMs);
        return await connectAndRun(
            client,
            () => client.connect(transport, { timeout: 5_000 }),
            (connectError, connectMs) => ({ client, trace, connectError, connectMs, exchanges }),
            body
        );
    } finally {
        await peer.close();
    }
}
