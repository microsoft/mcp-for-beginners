import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { SdkError, SdkErrorCode, UnsupportedProtocolVersionError } from '@modelcontextprotocol/client';

import { FORECAST, WEATHER_TOKEN } from '../src/peers.js';
import { tryTool } from '../src/outcomes.js';
import { withStdioPeer } from '../src/session.js';
import { LEGACY, MODERN, proveRevision, requireModern, SilentDowngradeError } from '../src/trace.js';

const PIN = { pin: MODERN };
const NO_FALLBACK = `Version negotiation failed: the server did not offer pinned protocol version ${MODERN} via server/discover (no fallback in pin mode)`;
const SILENT_MS = 500;

function assertSdkError(error: unknown, code: SdkErrorCode): asserts error is SdkError {
    assert.ok(error instanceof SdkError, `expected an SdkError, got ${String(error)}`);
    assert.equal(error.code, code);
}

describe('a silent downgrade fails', () => {
    it('pin mode refuses a 2025-11-25 peer before initialize', { timeout: 20_000 }, async () => {
        await withStdioPeer('legacy_peer.py', { mode: PIN }, async ({ client, trace, connectError }) => {
            assertSdkError(connectError, SdkErrorCode.EraNegotiationFailed);
            assert.equal(connectError.message, NO_FALLBACK);
            assert.deepEqual(trace.sentMethods(), ['server/discover']);
            assert.equal(client.getProtocolEra(), undefined);
        });
    });

    it("pin mode with a sibling probe never starts the session's own process", { timeout: 20_000 }, async () => {
        await withStdioPeer('legacy_peer.py', { mode: PIN, probe: 'sibling' }, async ({ trace, connectError }) => {
            assertSdkError(connectError, SdkErrorCode.EraNegotiationFailed);
            assert.deepEqual(trace.records, []);
        });
    });

    it('the default mode speaks 2025-11-25 with no probe, and the trace guard catches it', { timeout: 20_000 }, async () => {
        await withStdioPeer('legacy_peer.py', {}, async ({ client, trace, connectError }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'legacy');
            assert.equal(client.getNegotiatedProtocolVersion(), LEGACY);

            const outcome = await tryTool(client, 'get_forecast', { city: 'Seattle' });
            assert.deepEqual([outcome.status, outcome.structured], ['ok', FORECAST]);

            assert.deepEqual(trace.sentMethods(), ['initialize', 'notifications/initialized', 'tools/list', 'tools/call']);
            assert.throws(() => requireModern(trace.records), SilentDowngradeError);
        });
    });

    it('the default mode fails loudly against a 2026-07-28-only peer', { timeout: 20_000 }, async () => {
        await withStdioPeer('auth_error_peer.py', { env: { WEATHER_TOKEN } }, async ({ trace, connectError }) => {
            assert.ok(connectError instanceof UnsupportedProtocolVersionError, String(connectError));
            assert.equal(connectError.code, -32022);
            assert.deepEqual(connectError.supported, [MODERN]);
            assert.equal(connectError.requested, LEGACY);
            assert.deepEqual(trace.sentMethods(), ['initialize']);
        });
    });
});

describe('a peer that never answers the probe', () => {
    it(`counts as legacy on stdio after the ${SILENT_MS} ms probe timeout in auto mode`, { timeout: 20_000 }, async () => {
        await withStdioPeer(
            'legacy_peer.py',
            { args: ['--discover-error', 'silent'], mode: 'auto', probeTimeoutMs: SILENT_MS },
            async ({ client, trace, connectError, connectMs }) => {
                assert.equal(connectError, undefined);
                assert.equal(client.getProtocolEra(), 'legacy');
                assert.equal(trace.replyTo('server/discover'), undefined);
                assert.deepEqual(trace.sentMethods(), ['server/discover', 'initialize', 'notifications/initialized']);
                assert.ok(connectMs >= SILENT_MS - 50, `connect took ${connectMs} ms, before the probe timeout`);
            }
        );
    });

    it('fails in pin mode instead of falling back', { timeout: 20_000 }, async () => {
        await withStdioPeer(
            'legacy_peer.py',
            { args: ['--discover-error', 'silent'], mode: PIN, probeTimeoutMs: SILENT_MS },
            async ({ trace, connectError }) => {
                assertSdkError(connectError, SdkErrorCode.EraNegotiationFailed);
                assert.deepEqual(trace.sentMethods(), ['server/discover']);
            }
        );
    });

    for (const mode of ['silent', 'garbage']) {
        it(`fails within the bound when the peer is dead (${mode})`, { timeout: 20_000 }, async () => {
            await withStdioPeer(
                'broken_peer.py',
                { args: ['--mode', mode], mode: 'auto', probeTimeoutMs: SILENT_MS, requestTimeoutMs: 1_500 },
                async ({ trace, connectError, connectMs }) => {
                    // Silence on stdio reads as legacy, so auto mode tries initialize, which times out too.
                    assertSdkError(connectError, SdkErrorCode.RequestTimeout);
                    assert.deepEqual(trace.sentMethods(), ['server/discover', 'initialize']);
                    assert.ok(connectMs < 2 * SILENT_MS + 1_500 + 2_000, `connect took ${connectMs} ms`);
                    assert.equal(proveRevision(trace.records).era, 'unproven');
                }
            );
        });
    }
});
