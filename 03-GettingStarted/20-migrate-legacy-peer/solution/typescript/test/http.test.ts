import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { InsufficientScopeError, SdkError, SdkErrorCode, SdkHttpError } from '@modelcontextprotocol/client';

import { FORECAST } from '../src/peers.js';
import { tryTool } from '../src/outcomes.js';
import { withHttpPeer } from '../src/session.js';
import { LEGACY, MODERN } from '../src/trace.js';

function assertHttpError(error: unknown, code: SdkErrorCode, status: number): void {
    assert.ok(error instanceof SdkHttpError, `expected an SdkHttpError, got ${String(error)}`);
    assert.equal(error.code, code);
    assert.equal(error.status, status);
}

/** Answer `server/discover` locally; send everything else to the real peer. */
function discoverAnswer(answer: (init: RequestInit | undefined) => Promise<Response> | Response) {
    return (rpcMethod: string, init: RequestInit | undefined) => (rpcMethod === 'server/discover' ? answer(init) : undefined);
}

const ONLY_THE_PROBE = (status: number) => [{ httpMethod: 'POST', rpcMethod: 'server/discover', status }];

describe('auth never selects an era over Streamable HTTP', () => {
    it('a 401 on the probe rejects connect() and never sends initialize', { timeout: 20_000 }, async () => {
        await withHttpPeer(401, { mode: 'auto' }, async ({ connectError, exchanges, trace }) => {
            assertHttpError(connectError, SdkErrorCode.ClientHttpAuthentication, 401);
            assert.deepEqual(exchanges, ONLY_THE_PROBE(401));
            assert.ok(!trace.sentMethods().includes('initialize'));
        });
    });

    it('a 403 with insufficient_scope escapes as InsufficientScopeError and never sends initialize', { timeout: 20_000 }, async () => {
        await withHttpPeer(403, { mode: 'auto' }, async ({ connectError, exchanges }) => {
            // http_peer.py adds `WWW-Authenticate: Bearer error="insufficient_scope"`, so the
            // transport raises its OAuth error, which isn't an SdkError.
            assert.ok(connectError instanceof InsufficientScopeError, String(connectError));
            assert.ok(!(connectError instanceof SdkError));
            assert.deepEqual(exchanges, ONLY_THE_PROBE(403));
        });
    });

    it('a bare 403 on the probe rejects with ClientHttpForbidden', { timeout: 20_000 }, async () => {
        const stub = discoverAnswer(() => new Response(null, { status: 403 }));
        await withHttpPeer(400, { mode: 'auto', stub }, async ({ connectError, exchanges }) => {
            assertHttpError(connectError, SdkErrorCode.ClientHttpForbidden, 403);
            assert.deepEqual(exchanges, ONLY_THE_PROBE(403));
        });
    });
});

describe('an outage is not era evidence over Streamable HTTP', () => {
    it('a 500 on the probe rejects with EraNegotiationFailed', { timeout: 20_000 }, async () => {
        const stub = discoverAnswer(() => new Response('unavailable', { status: 500 }));
        await withHttpPeer(400, { mode: 'auto', stub }, async ({ connectError, exchanges }) => {
            assertHttpError(connectError, SdkErrorCode.EraNegotiationFailed, 500);
            assert.deepEqual(exchanges, ONLY_THE_PROBE(500));
        });
    });

    it('no answer within the probe timeout rejects with RequestTimeout', { timeout: 20_000 }, async () => {
        const stub = discoverAnswer(
            init =>
                new Promise<Response>((_resolve, reject) => {
                    init?.signal?.addEventListener('abort', () => reject(new Error('aborted by the client')));
                })
        );
        await withHttpPeer(400, { mode: 'auto', probeTimeoutMs: 500, stub }, async ({ connectError, trace }) => {
            assert.ok(connectError instanceof SdkError, String(connectError));
            assert.equal(connectError.code, SdkErrorCode.RequestTimeout);
            assert.deepEqual(trace.sentMethods(), ['server/discover']);
        });
    });
});

describe('an empty 400 on the probe', () => {
    it('falls back to 2025-11-25 in auto mode', { timeout: 20_000 }, async () => {
        await withHttpPeer(400, { mode: 'auto' }, async ({ client, connectError, exchanges }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'legacy');
            assert.equal(client.getNegotiatedProtocolVersion(), LEGACY);

            const outcome = await tryTool(client, 'get_forecast', { city: 'Seattle' });
            assert.deepEqual([outcome.status, outcome.structured], ['ok', FORECAST]);

            assert.deepEqual(
                exchanges.filter(exchange => exchange.rpcMethod !== undefined).map(({ rpcMethod, status }) => [rpcMethod, status]),
                [
                    ['server/discover', 400],
                    ['initialize', 200],
                    ['notifications/initialized', 202],
                    ['tools/list', 200],
                    ['tools/call', 200]
                ]
            );
        });
    });

    it('fails in pin mode instead of falling back', { timeout: 20_000 }, async () => {
        await withHttpPeer(400, { mode: { pin: MODERN } }, async ({ connectError, exchanges }) => {
            assert.ok(connectError instanceof SdkError, String(connectError));
            assert.equal(connectError.code, SdkErrorCode.EraNegotiationFailed);
            assert.deepEqual(exchanges, ONLY_THE_PROBE(400));
        });
    });
});
