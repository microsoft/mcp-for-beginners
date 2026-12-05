// Count the requests that reach the catalog server for each caching scenario.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';
import { setImmediate as nextTurn } from 'node:timers/promises';
import { test, type TestContext } from 'node:test';
import { fileURLToPath } from 'node:url';
import {
    Client, InMemoryResponseCacheStore, SdkErrorCode, StreamableHTTPClientTransport, type ReadResourceResult
} from '@modelcontextprotocol/client';
import { createCatalogClient, readWithInput, SPEC, type AuthorizationContext } from '../src/cache-client.js';
import {
    createCatalogEndpoint, ITEM_TTL_MS, PROFILE_URI, REPORT_STATE, REPORT_URI, RequestLog, SECOND_PAGE,
    type CatalogEndpoint
} from '../src/catalog.js';

const ITEM = 'catalog://items/001';
const OTHER_ITEM = 'catalog://items/002';
const ALICE: AuthorizationContext = {
    issuer: 'https://issuer.example', subject: 'alice', tenant: 'team-a',
    audience: 'https://contoso.example/mcp', scopes: ['profile:read'],
    credentialId: 'fixture-credential-alice', policyRevision: 'fixture-policy-1'
};
const BOB: AuthorizationContext = { ...ALICE, subject: 'bob', credentialId: 'fixture-credential-bob' };

const text = (result: ReadResourceResult): string => {
    const content = result.contents[0];
    return content !== undefined && 'text' in content ? content.text : '';
};

test('stdio rejects an unsupported version after a supported request', { timeout: 10_000 }, async t => {
    const process = spawn(globalThis.process.execPath, [fileURLToPath(new URL('../src/server.js', import.meta.url))]);
    const lines = createInterface({ input: process.stdout });
    t.after(() => {
        lines.close();
        process.kill();
    });
    const responses = lines[Symbol.asyncIterator]();
    const read = async (id: number, version: string) => {
        process.stdin.write(JSON.stringify({
            jsonrpc: '2.0', id, method: 'resources/read', params: {
                uri: ITEM,
                _meta: {
                    'io.modelcontextprotocol/protocolVersion': version,
                    'io.modelcontextprotocol/clientCapabilities': {},
                    'io.modelcontextprotocol/clientInfo': { name: 'wire-learner', version: '1.0.0' }
                }
            }
        }) + '\n');
        const line = await responses.next();
        assert.equal(line.done, false, 'server closed stdout without answering');
        const response = JSON.parse(line.value);
        assert.equal(response.id, id);
        return response;
    };

    assert.equal((await read(1, SPEC)).result.contents[0].text, 'Item 001 (response 1)');
    const rejected = await read(2, '1900-01-01');
    assert.equal(rejected.error.code, -32022);
    assert.ok(rejected.error.data.supported.includes(SPEC));
    assert.equal((await read(3, SPEC)).result.contents[0].text, 'Item 001 (response 2)');
});

function serve(t: TestContext): { log: RequestLog; endpoint: CatalogEndpoint } {
    const log = new RequestLog();
    const endpoint = createCatalogEndpoint(log);
    t.after(() => endpoint.handler.close());
    return { log, endpoint };
}

async function connect(
    t: TestContext, endpoint: CatalogEndpoint, client: Client, token = 'Bearer local-alice'
): Promise<Client> {
    await client.connect(new StreamableHTTPClientTransport(new URL('http://cache.test/mcp'), {
        fetch: endpoint.fetch, requestInit: { headers: { Authorization: token } }
    }));
    t.after(() => client.close());
    assert.equal(client.getNegotiatedProtocolVersion(), SPEC);
    return client;
}

/** Resolve after the client has handled `method` and finished its eviction. */
function notified(client: Client, method: 'notifications/resources/list_changed' | 'notifications/resources/updated') {
    return new Promise<void>(resolve => client.setNotificationHandler(method, () => resolve()))
        .then(() => nextTurn()).then(() => nextTurn());
}

test('cold, warm and expired reads count server requests', async t => {
    // The client reads Date.now when it's built, so mock the clock first.
    t.mock.timers.enable({ apis: ['Date'], now: 0 });
    const { log, endpoint } = serve(t);
    const client = await connect(t, endpoint, createCatalogClient(ALICE));

    assert.equal(text(await client.readResource({ uri: ITEM })), 'Item 001 (response 1)');
    assert.equal(log.served('resources/read', ITEM), 1, 'a cold read reaches the server');

    t.mock.timers.tick(ITEM_TTL_MS - 1);
    assert.equal(text(await client.readResource({ uri: ITEM })), 'Item 001 (response 1)');
    assert.equal(log.served('resources/read', ITEM), 1, 'a warm read stays local');

    t.mock.timers.tick(1);
    assert.equal(text(await client.readResource({ uri: ITEM })), 'Item 001 (response 2)');
    assert.equal(log.served('resources/read', ITEM), 2, 'an expired read reaches the server once');
});

test('the first-page walk is cached and each explicit cursor reaches the server', async t => {
    const { log, endpoint } = serve(t);
    const client = await connect(t, endpoint, createCatalogClient(ALICE));

    assert.equal((await client.listResources()).resources.length, 6);
    assert.deepEqual(log.requests, [['resources/list', null], ['resources/list', SECOND_PAGE]]);
    await client.listResources();
    assert.equal(log.served('resources/list'), 2, 'a warm list stays local');

    for (let i = 1; i <= 2; i++) {
        const page = await client.listResources({ cursor: SECOND_PAGE });
        assert.deepEqual(page.resources.map(r => r.uri), [PROFILE_URI, 'status://live', REPORT_URI]);
        assert.equal(log.served('resources/list', SECOND_PAGE), 1 + i, 'an explicit cursor is never served from the cache');
    }
});

test('an empty cursor reaches the server and a refresh restarts from the first page', async t => {
    const { log, endpoint } = serve(t);
    const client = await connect(t, endpoint, createCatalogClient(ALICE));
    await client.listResources();

    // An empty cursor is a cursor. It isn't the end of the list or the first page.
    await assert.rejects(client.listResources({ cursor: '' }), { code: -32602 });
    assert.equal(log.served('resources/list', ''), 1);
    assert.equal(log.served('resources/list', null), 1, "the empty cursor wasn't treated as omitted");

    // SDK 2.4.0 doesn't drop cached pages on -32602, so discard them yourself.
    await client.listResources(undefined, { cacheMode: 'refresh' });
    assert.deepEqual(log.requests.slice(-2), [['resources/list', null], ['resources/list', SECOND_PAGE]]);
});

test("a caller switch never serves another context's private entry", async t => {
    const { log, endpoint } = serve(t);
    const store = new InMemoryResponseCacheStore();
    const alice = await connect(t, endpoint, createCatalogClient(ALICE, store), 'Bearer local-alice');
    const bob = await connect(t, endpoint, createCatalogClient(BOB, store), 'Bearer local-bob');

    assert.equal(text(await alice.readResource({ uri: PROFILE_URI })), 'Profile for alice (response 1)');
    const bobProfile = text(await bob.readResource({ uri: PROFILE_URI }));
    assert.equal(bobProfile, 'Profile for bob (response 2)');
    assert.equal(text(await alice.readResource({ uri: PROFILE_URI })), 'Profile for alice (response 1)');
    assert.equal(text(await bob.readResource({ uri: PROFILE_URI })), 'Profile for bob (response 2)');
    assert.equal(log.served('resources/read', PROFILE_URI), 2, 'each context fetched its own private entry once');

    // A public entry may be shared between contexts on one store.
    assert.equal(text(await alice.readResource({ uri: ITEM })), 'Item 001 (response 3)');
    assert.equal(text(await bob.readResource({ uri: ITEM })), 'Item 001 (response 3)');
    assert.equal(log.served('resources/read', ITEM), 1);
});

test('a list change invalidates a fresh list entry once', async t => {
    const { log, endpoint } = serve(t);
    const client = await connect(t, endpoint, createCatalogClient(ALICE));
    await client.listResources();
    await client.readResource({ uri: ITEM });

    const subscription = await client.listen({ resourcesListChanged: true });
    t.after(() => subscription.close());
    assert.equal(subscription.honoredFilter.resourcesListChanged, true);
    const changed = notified(client, 'notifications/resources/list_changed');
    endpoint.handler.notify.resourcesChanged();
    await changed;

    await client.listResources();
    assert.equal(log.served('resources/list', null), 2, 'the fresh list entry was invalidated');
    await client.listResources();
    assert.equal(log.served('resources/list', null), 2, 'the refetched list is warm again');
    await client.readResource({ uri: ITEM });
    assert.equal(log.served('resources/read', ITEM), 1, 'a list change leaves read entries alone');
});

test('a resource update invalidates only that URI', async t => {
    const { log, endpoint } = serve(t);
    const client = await connect(t, endpoint, createCatalogClient(ALICE));
    await client.readResource({ uri: ITEM });
    await client.readResource({ uri: OTHER_ITEM });

    const subscription = await client.listen({ resourceSubscriptions: [ITEM] });
    t.after(() => subscription.close());
    const updated = notified(client, 'notifications/resources/updated');
    endpoint.handler.notify.resourceUpdated(ITEM);
    await updated;

    await client.readResource({ uri: ITEM });
    await client.readResource({ uri: ITEM });
    await client.readResource({ uri: OTHER_ITEM });
    assert.equal(log.served('resources/read', ITEM), 2);
    assert.equal(log.served('resources/read', OTHER_ITEM), 1);
});

test('MRTR rounds and seeded retries are never cached', async t => {
    const { log, endpoint } = serve(t);
    const client = await connect(t, endpoint, createCatalogClient(ALICE));
    const answer = (format: string) => () => ({ action: 'accept' as const, content: { format } });

    // With auto-fulfilment off, readResource() refuses an input_required result.
    await assert.rejects(client.readResource({ uri: REPORT_URI }), { code: SdkErrorCode.UnsupportedResultType });
    assert.equal(log.served('resources/read', REPORT_URI), 1);

    assert.equal(text(await readWithInput(client, REPORT_URI, answer('csv'))), 'Report for alice as csv (response 3)');
    assert.equal(text(await readWithInput(client, REPORT_URI, answer('json'))), 'Report for alice as json (response 5)');
    assert.deepEqual(log.requests.map(([, uri]) => uri), Array(5).fill(REPORT_URI), 'each round reached the server');

    await assert.rejects(client.readResource({ uri: REPORT_URI }), { code: SdkErrorCode.UnsupportedResultType });
    assert.equal(log.served('resources/read', REPORT_URI), 6, 'no round left an entry behind');
});

test('canary: SDK 2.4.0 readResource() caches a result reached through input_required', async t => {
    // If this fails, the SDK stopped caching MRTR results. Re-check the lab's guard.
    const { log, endpoint } = serve(t);
    const client = new Client({ name: 'auto-fulfil', version: '1.0.0' }, {
        versionNegotiation: { mode: { pin: SPEC } }, capabilities: { elicitation: { form: {} } }
    });
    client.setRequestHandler('elicitation/create', async () => ({ action: 'accept', content: { format: 'csv' } }));
    await connect(t, endpoint, client);

    assert.equal(text(await client.readResource({ uri: REPORT_URI })), 'Report for alice as csv (response 2)');
    assert.equal(log.served('resources/read', REPORT_URI), 2);
    // A seeded retry, as an app that drives MRTR rounds itself would send it.
    const retry = {
        uri: REPORT_URI,
        inputResponses: { format: { action: 'accept', content: { format: 'json' } } },
        requestState: REPORT_STATE
    };
    const seeded = await client.readResource(retry);
    assert.equal(text(seeded), 'Report for alice as csv (response 2)', 'the seeded json retry got the cached csv result');
    assert.equal(log.served('resources/read', REPORT_URI), 2);
});

test('stdio rejects an unsupported version after a supported request', { timeout: 10_000 }, async t => {
    const server = spawn(process.execPath, [fileURLToPath(new URL('../src/server.js', import.meta.url))]);
    const lines = createInterface({ input: server.stdout });
    t.after(() => {
        lines.close();
        server.kill();
    });
    const replies = lines[Symbol.asyncIterator]();
    async function read(id: number, version: string) {
        server.stdin.write(JSON.stringify({
            jsonrpc: '2.0', id, method: 'resources/read', params: {
                uri: ITEM,
                _meta: {
                    'io.modelcontextprotocol/protocolVersion': version,
                    'io.modelcontextprotocol/clientCapabilities': {},
                    'io.modelcontextprotocol/clientInfo': { name: 'wire-learner', version: '1.0.0' }
                }
            }
        }) + '\n');
        const line = await replies.next();
        assert.equal(line.done, false, 'server closed stdout without answering');
        const reply = JSON.parse(line.value!);
        assert.equal(reply.id, id);
        return reply;
    }

    assert.equal((await read(1, SPEC)).result.contents[0].text, 'Item 001 (response 1)');
    assert.equal((await read(2, '1900-01-01')).error?.code, -32022);
    assert.equal((await read(3, SPEC)).result.contents[0].text, 'Item 001 (response 2)');
});
