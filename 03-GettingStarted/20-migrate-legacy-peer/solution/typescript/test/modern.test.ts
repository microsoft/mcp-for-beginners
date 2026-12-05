import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { FORECAST, WEATHER_TOKEN } from '../src/peers.js';
import { tryTool } from '../src/outcomes.js';
import { withStdioPeer } from '../src/session.js';
import { MODERN, PROTOCOL_VERSION_KEY, proveRevision, requireModern, SilentDowngradeError } from '../src/trace.js';

const TOKEN = { WEATHER_TOKEN };

describe('a 2026-07-28 peer in auto mode', () => {
    it('discovers 2026-07-28, never sends initialize, and gets schema-valid structured content', { timeout: 20_000 }, async () => {
        await withStdioPeer('auth_error_peer.py', { env: TOKEN, mode: 'auto' }, async ({ client, trace, connectError }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'modern');
            assert.equal(client.getNegotiatedProtocolVersion(), MODERN);

            const outcome = await tryTool(client, 'get_forecast', { city: 'Seattle' });
            assert.equal(outcome.status, 'ok', outcome.detail);
            assert.deepEqual(outcome.structured, FORECAST);

            assert.deepEqual(trace.sentMethods(), ['server/discover', 'tools/list', 'tools/call']);
            assert.ok(!trace.sentMethods().includes('initialize'));
            const discover = trace.replyTo('server/discover');
            assert.deepEqual(discover?.result?.supportedVersions, [MODERN]);
            for (const { dir, message } of trace.records) {
                if (dir === 'client->server' && message.id !== undefined) {
                    assert.equal(message.params?._meta?.[PROTOCOL_VERSION_KEY], MODERN, `${message.method} must carry ${MODERN}`);
                }
            }
            assert.deepEqual(requireModern(trace.records), {
                era: 'modern',
                version: MODERN,
                detail: `server/discover succeeded and every later request carried ${MODERN}`
            });
        });
    });

    it("probes on a sibling process with the base StdioClientTransport, so the session trace can't prove the era", { timeout: 20_000 }, async () => {
        await withStdioPeer('auth_error_peer.py', { env: TOKEN, mode: 'auto', probe: 'sibling' }, async ({ client, trace, connectError }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'modern');

            const outcome = await tryTool(client, 'get_forecast', { city: 'Seattle' });
            assert.equal(outcome.status, 'ok', outcome.detail);

            // The probe ran on another process, so this wire starts with tools/list.
            assert.deepEqual(trace.sentMethods(), ['tools/list', 'tools/call']);
            assert.equal(proveRevision(trace.records).era, 'unproven');
            assert.throws(() => requireModern(trace.records), SilentDowngradeError);
        });
    });
});
