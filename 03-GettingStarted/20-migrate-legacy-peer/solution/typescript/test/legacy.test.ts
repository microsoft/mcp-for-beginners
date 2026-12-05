import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { FORECAST } from '../src/peers.js';
import { tryTool } from '../src/outcomes.js';
import { withStdioPeer } from '../src/session.js';
import { LEGACY, proveRevision, requireModern, SilentDowngradeError } from '../src/trace.js';

/** How `legacy_peer.py --discover-error <flavor>` answers the probe. */
const FLAVORS = {
    'method-not-found': { error: -32601 },
    'invalid-params': { error: -32602 },
    'implementation-defined': { error: -32000 },
    'empty-result': { result: {} }
} as const;

describe('a 2025-11-25 peer in auto mode', () => {
    for (const [flavor, reply] of Object.entries(FLAVORS)) {
        it(`falls back to initialize when server/discover gets ${flavor}`, { timeout: 20_000 }, async () => {
            await withStdioPeer('legacy_peer.py', { args: ['--discover-error', flavor], mode: 'auto' }, async ({ client, trace, connectError }) => {
                assert.equal(connectError, undefined);
                assert.equal(client.getProtocolEra(), 'legacy');
                assert.equal(client.getNegotiatedProtocolVersion(), LEGACY);

                const probe = trace.replyTo('server/discover');
                if ('error' in reply) {
                    assert.equal(probe?.error?.code, reply.error);
                } else {
                    assert.deepEqual(probe?.result, reply.result);
                }
                assert.deepEqual(trace.sentMethods(), ['server/discover', 'initialize', 'notifications/initialized']);

                const outcome = await tryTool(client, 'get_forecast', { city: 'Seattle' });
                assert.equal(outcome.status, 'ok', outcome.detail);
                assert.deepEqual(outcome.structured, FORECAST);

                assert.deepEqual(proveRevision(trace.records), { era: 'legacy', version: LEGACY, detail: `initialize negotiated ${LEGACY}` });
                assert.throws(() => requireModern(trace.records), SilentDowngradeError);
            });
        });
    }

    it('shows initialize but not the probe when the base StdioClientTransport probes on a sibling process', { timeout: 20_000 }, async () => {
        await withStdioPeer('legacy_peer.py', { mode: 'auto', probe: 'sibling' }, async ({ client, trace, connectError }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'legacy');
            assert.equal(client.getNegotiatedProtocolVersion(), LEGACY);
            assert.deepEqual(trace.sentMethods(), ['initialize', 'notifications/initialized']);
            assert.equal(proveRevision(trace.records).era, 'legacy');
        });
    });
});
