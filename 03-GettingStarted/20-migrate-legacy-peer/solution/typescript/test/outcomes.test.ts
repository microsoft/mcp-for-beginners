import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { SdkError, SdkErrorCode, UnsupportedProtocolVersionError } from '@modelcontextprotocol/client';

import { FORECAST, WEATHER_TOKEN } from '../src/peers.js';
import { tryResources, tryTool } from '../src/outcomes.js';
import { PERMISSION_DENIED, PermissionDeniedError } from '../src/policy.js';
import { withStdioPeer } from '../src/session.js';
import { MODERN, requireModern } from '../src/trace.js';

describe('unsupported is not failed', () => {
    it('reports a missing capability and a missing tool as unsupported without sending them', { timeout: 20_000 }, async () => {
        await withStdioPeer('legacy_peer.py', { mode: 'auto' }, async ({ client, trace, connectError }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'legacy');
            assert.deepEqual(client.getServerCapabilities(), { tools: {} });

            const resources = await tryResources(client);
            const alerts = await tryTool(client, 'get_alerts', { city: 'Seattle' });
            assert.deepEqual([resources.status, alerts.status], ['unsupported', 'unsupported']);

            const sent = trace.sentMethods();
            assert.ok(!sent.includes('resources/list'), 'resources/list must not be sent');
            assert.ok(sent.includes('tools/list'));
            assert.ok(!sent.includes('tools/call'), 'tools/call must not be sent');
        });
    });
});

describe('a permission error is a failure, never a downgrade', () => {
    it('a denied tools/call is failed, and the session stays on 2026-07-28', { timeout: 20_000 }, async () => {
        await withStdioPeer('auth_error_peer.py', { mode: 'auto' }, async ({ client, trace, connectError }) => {
            assert.equal(connectError, undefined);
            assert.equal(client.getProtocolEra(), 'modern');

            const denied = await tryTool(client, 'get_forecast', { city: 'Seattle' });
            assert.equal(denied.status, 'failed');
            assert.equal(denied.detail, `JSON-RPC error ${PERMISSION_DENIED}: Permission denied: set WEATHER_TOKEN`);

            assert.equal(client.getProtocolEra(), 'modern');
            assert.ok(!trace.sentMethods().includes('initialize'));
            assert.equal(requireModern(trace.records).version, MODERN);
        });
        await withStdioPeer('auth_error_peer.py', { mode: 'auto', env: { WEATHER_TOKEN } }, async ({ client }) => {
            const granted = await tryTool(client, 'get_forecast', { city: 'Seattle' });
            assert.deepEqual([granted.status, granted.structured], ['ok', FORECAST]);
        });
    });

    it('SDK 2.4.0 auto mode reads a denied stdio probe as legacy and sends initialize', { timeout: 20_000 }, async () => {
        await withStdioPeer('auth_error_peer.py', { args: ['--guard-discover'], mode: 'auto' }, async ({ trace, connectError }) => {
            assert.equal(trace.replyTo('server/discover')?.error?.code, PERMISSION_DENIED);
            assert.deepEqual(trace.sentMethods(), ['server/discover', 'initialize']);
            // The strict peer refuses the fallback, so connect() fails, but for the wrong reason.
            assert.ok(connectError instanceof UnsupportedProtocolVersionError, String(connectError));
        });
    });

    it('the lab guard stops a denied stdio probe before initialize', { timeout: 20_000 }, async () => {
        await withStdioPeer(
            'auth_error_peer.py',
            { args: ['--guard-discover'], mode: 'auto', refusePermissionFallback: true },
            async ({ trace, connectError }) => {
                assert.ok(connectError instanceof PermissionDeniedError, String(connectError));
                assert.deepEqual(trace.sentMethods(), ['server/discover']);
            }
        );
    });

    it('pin mode also stops a denied stdio probe before initialize', { timeout: 20_000 }, async () => {
        await withStdioPeer('auth_error_peer.py', { args: ['--guard-discover'], mode: { pin: MODERN } }, async ({ trace, connectError }) => {
            assert.ok(connectError instanceof SdkError, String(connectError));
            assert.equal(connectError.code, SdkErrorCode.EraNegotiationFailed);
            assert.deepEqual(trace.sentMethods(), ['server/discover']);
        });
    });
});
