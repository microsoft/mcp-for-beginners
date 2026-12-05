// A catalog that tells clients how long each result stays fresh.
import {
    acceptedContent, createMcpHandler, inputRequired, inputResponse, ProtocolError, Server,
    type McpHttpHandler, type ServerEventBus
} from '@modelcontextprotocol/server';
import * as z from 'zod/v4';

export const PAGE_SIZE = 3;
export const CATALOG_TTL_MS = 60_000;
export const ITEM_TTL_MS = 300_000;
export const PROFILE_TTL_MS = 30_000;
export const REPORT_TTL_MS = 30_000;
export const SECOND_PAGE = `catalog-v1:${PAGE_SIZE}`;
export const ITEMS: ReadonlyMap<string, string> = new Map(
    [1, 2, 3].map(n => [`catalog://items/${String(n).padStart(3, '0')}`, `Item ${String(n).padStart(3, '0')}`])
);
export const PROFILE_URI = 'account://profile';
export const STATUS_URI = 'status://live';
export const REPORT_URI = 'report://export';
// Names the step the exchange is on. It carries no data; seal real state (see lesson 3.18).
export const REPORT_STATE = 'awaiting-format';
export const DEFAULT_CALLER = 'the signed-in user';
const FORMAT_SCHEMA = z.object({ format: z.enum(['csv', 'json']) });
const RESOURCES = [
    ...[...ITEMS].map(([uri, name]) => ({ uri, name, mimeType: 'text/plain' })),
    { uri: PROFILE_URI, name: "Signed-in user's profile", mimeType: 'text/plain' },
    { uri: STATUS_URI, name: 'Live status', mimeType: 'text/plain' },
    { uri: REPORT_URI, name: 'Export report (asks for a format)', mimeType: 'text/plain' }
];

/** Every request that reached a handler, so tests can tell cache hits from misses. */
export class RequestLog {
    /** `[method, cursor or URI]` in arrival order. A first page has a `null` cursor. */
    readonly requests: Array<[string, string | null]> = [];
    reads = 0;

    /** Count requests for `method`, optionally only those with this cursor or URI. */
    served(method: string, key?: string | null): number {
        return this.requests.filter(([m, k]) => m === method && (key === undefined || k === key)).length;
    }
}

/**
 * Create the catalog server; each read reports its server response number.
 *
 * `caller` stands in for the identity your authentication middleware resolves.
 * The low-level `Server` is used because the catalog controls its own pages.
 */
export function buildServer(log: RequestLog, caller = DEFAULT_CALLER): Server {
    const server = new Server({ name: 'cached-catalog', version: '1.0.0' }, {
        capabilities: { resources: { listChanged: true, subscribe: true } },
        cacheHints: { 'resources/list': { ttlMs: CATALOG_TTL_MS, cacheScope: 'public' } }
    });

    server.setRequestHandler('resources/list', async request => {
        const cursor = request.params?.cursor ?? null;
        log.requests.push(['resources/list', cursor]);
        let offset: number;
        if (cursor === null) offset = 0;
        else if (cursor === SECOND_PAGE) offset = PAGE_SIZE;
        else throw new ProtocolError(-32602, 'Invalid or stale catalog cursor');
        const end = offset + PAGE_SIZE;
        return {
            resources: RESOURCES.slice(offset, end),
            ...(end < RESOURCES.length ? { nextCursor: SECOND_PAGE } : {})
        };
    });

    server.setRequestHandler('resources/read', async (request, ctx) => {
        log.reads += 1;
        const uri = request.params.uri;
        log.requests.push(['resources/read', uri]);
        let text: string;
        let ttlMs: number;
        let cacheScope: 'public' | 'private';
        const item = ITEMS.get(uri);
        if (item !== undefined) {
            [text, ttlMs, cacheScope] = [item, ITEM_TTL_MS, 'public'];
        } else if (uri === PROFILE_URI) {
            // Private results may be reused only within one authorization context.
            [text, ttlMs, cacheScope] = [`Profile for ${caller}`, PROFILE_TTL_MS, 'private'];
        } else if (uri === STATUS_URI) {
            [text, ttlMs, cacheScope] = ['Live status', 0, 'private'];
        } else if (uri === REPORT_URI) {
            const answer = inputResponse(ctx.mcpReq.inputResponses, 'format');
            if (ctx.mcpReq.requestState() !== REPORT_STATE || answer.kind !== 'elicit') {
                // An interim result: it carries no cache hints and is never cached.
                return inputRequired({
                    inputRequests: { format: inputRequired.elicit({
                        message: 'Choose an export format.', requestedSchema: FORMAT_SCHEMA
                    }) },
                    requestState: REPORT_STATE
                });
            }
            const accepted = acceptedContent(ctx.mcpReq.inputResponses, 'format', FORMAT_SCHEMA);
            if (accepted === undefined) throw new ProtocolError(-32602, 'The export needs a csv or json format');
            // The answer isn't part of the cache key, so clients must never cache this result.
            [text, ttlMs, cacheScope] = [`Report for ${caller} as ${accepted.format}`, REPORT_TTL_MS, 'private'];
        } else {
            throw new ProtocolError(-32602, 'Unknown catalog resource');
        }
        return {
            contents: [{ uri, mimeType: 'text/plain', text: `${text} (response ${log.reads})` }],
            ttlMs,
            cacheScope
        };
    });

    return server;
}

/** Local teaching credentials. Real middleware validates a token before choosing a caller. */
export const FIXTURE_CALLERS: ReadonlyMap<string, string> = new Map([
    ['Bearer local-alice', 'alice'],
    ['Bearer local-bob', 'bob']
]);

export interface CatalogEndpoint {
    handler: McpHttpHandler;
    /** A `fetch` for `StreamableHTTPClientTransport` that serves requests in process. */
    fetch: (input: string | URL, init?: RequestInit) => Promise<Response>;
}

/** Serve the catalog over Streamable HTTP in process, behind fixture authentication. */
export function createCatalogEndpoint(log: RequestLog, bus?: ServerEventBus): CatalogEndpoint {
    const handler = createMcpHandler(
        ({ authInfo }) => buildServer(log, String(authInfo?.extra?.caller ?? DEFAULT_CALLER)),
        { legacy: 'reject', ...(bus ? { bus } : {}) }
    );
    return {
        handler,
        fetch: async (input, init) => {
            const request = new Request(input, init);
            const caller = FIXTURE_CALLERS.get(request.headers.get('authorization') ?? '');
            if (caller === undefined) return new Response('Use a documented local fixture credential', { status: 401 });
            return handler.fetch(request, {
                authInfo: { token: 'fixture', clientId: 'cache-lab', scopes: ['profile:read'], extra: { caller } }
            });
        }
    };
}
