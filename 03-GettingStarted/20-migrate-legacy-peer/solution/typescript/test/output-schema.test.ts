import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { BAD_FORECAST, WEATHER_TOKEN } from '../src/peers.js';
import type { StdioPeerScript } from '../src/peers.js';
import { tryTool } from '../src/outcomes.js';
import { withStdioPeer } from '../src/session.js';
import type { StdioRunOptions } from '../src/session.js';

const SCHEMA_MISMATCH =
    "JSON-RPC error -32602: Structured content does not match the tool's output schema: " +
    "data must have required property 'conditions', data/temperature_c must be number";

const PEERS: Record<'modern' | 'legacy', [StdioPeerScript, StdioRunOptions]> = {
    modern: ['auth_error_peer.py', { args: ['--bad-output'], env: { WEATHER_TOKEN }, mode: 'auto' }],
    legacy: ['legacy_peer.py', { args: ['--bad-output'], mode: 'auto' }]
};

describe('structured content that breaks the output schema', () => {
    for (const [era, [script, options]] of Object.entries(PEERS)) {
        it(`is rejected by the client and reported as failed (${era})`, { timeout: 20_000 }, async () => {
            await withStdioPeer(script, options, async ({ client, trace, connectError }) => {
                assert.equal(connectError, undefined);
                assert.equal(client.getProtocolEra(), era);

                const outcome = await tryTool(client, 'get_forecast', { city: 'Seattle' });
                assert.equal(outcome.status, 'failed');
                assert.equal(outcome.detail, SCHEMA_MISMATCH);

                // The call did run: the bad content is on the wire, and the client refused it.
                assert.deepEqual(trace.replyTo('tools/call')?.result?.structuredContent, BAD_FORECAST);
            });
        });
    }

    it("isn't checked by SDK 2.4.0 when callTool() runs before listTools()", { timeout: 20_000 }, async () => {
        const [script, options] = PEERS.modern;
        await withStdioPeer(script, options, async ({ client, trace }) => {
            const result = await client.callTool({ name: 'get_forecast', arguments: { city: 'Seattle' } });
            assert.deepEqual(result.structuredContent, BAD_FORECAST);
            assert.ok(!trace.sentMethods().includes('tools/list'));
        });
    });
});
