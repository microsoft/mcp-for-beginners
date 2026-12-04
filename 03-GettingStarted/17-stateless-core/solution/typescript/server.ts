import { AsyncLocalStorage } from 'node:async_hooks';
import { randomBytes } from 'node:crypto';
import { createServer, type Server } from 'node:http';
import type { AddressInfo } from 'node:net';
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import { toNodeHandler } from '@modelcontextprotocol/node';
import * as z from 'zod/v4';

const caller = new AsyncLocalStorage<string>();
const tokens = new Map([['Bearer local-alice', 'alice'], ['Bearer local-bob', 'bob']]);
const documents = new Map([['guide', 'Pass document keys explicitly; the server controls access.']]);
type Basket = { owner: string; expires: number; documents: string[] };
// Two server instances share this application store, not a protocol session.
const baskets = new Map<string, Basket>();
const owner = (): string => caller.getStore() ?? 'local-process';
const failure = (text: string) => ({ isError: true, content: [{ type: 'text' as const, text }] });
const complete = (data: Record<string, unknown>) => ({
    content: [{ type: 'text' as const, text: JSON.stringify(data) }], structuredContent: data
});

function buildServer(replica: string): McpServer {
    const server = new McpServer({ name: `Stateless basket ${replica}`, version: '1.0.0' });
    server.registerTool('create_basket', {
        description: 'Create a short-lived basket belonging to the current caller.', inputSchema: z.object({})
    }, () => {
        for (const [key, value] of baskets) if (value.expires <= Date.now()) baskets.delete(key);
        if (baskets.size >= 100) return failure('Basket limit reached; wait for expiry');
        const basket_id = randomBytes(24).toString('base64url');
        baskets.set(basket_id, { owner: owner(), expires: Date.now() + 300_000, documents: [] });
        return complete({ basket_id, replica });
    });
    server.registerTool('add_document', {
        description: 'Add an allowlisted document key, never a client-provided path.',
        inputSchema: z.object({ basket_id: z.string(), document: z.string() })
    }, ({ basket_id, document }) => {
        const basket = baskets.get(basket_id);
        if (!basket || basket.owner !== owner() || basket.expires <= Date.now()) return failure('Basket unavailable');
        const text = documents.get(document);
        if (!text) return failure('Unknown document key; choose guide');
        if (!basket.documents.includes(document)) basket.documents.push(document);
        return complete({ documents: [...basket.documents], text, replica });
    });
    return server;
}

if (!process.argv.includes('--http')) {
    await serveStdio(() => buildServer('stdio'), { legacy: 'reject' });
} else {
    const portIndex = process.argv.indexOf('--port');
    const port = portIndex < 0 ? 8017 : Number(process.argv[portIndex + 1]);
    const listeners: Server[] = [];
    const handlers = ['A', 'B'].map(replica => createMcpHandler(() => buildServer(replica), { legacy: 'reject' }));
    const listen = async (handler: ReturnType<typeof toNodeHandler>, requestedPort: number): Promise<number> => {
        const server = createServer((req, res) => {
            const host = req.headers.host?.split(':')[0];
            if (!['localhost', '127.0.0.1'].includes(host ?? '') || 'origin' in req.headers) {
                res.writeHead(403).end('Local non-browser clients only');
                return;
            }
            const principal = tokens.get(req.headers.authorization ?? '');
            if (!principal) {
                res.writeHead(401).end('Use a documented local teaching credential');
                return;
            }
            caller.run(principal, () => { void handler(req, res); });
        });
        listeners.push(server);
        await new Promise<void>((resolve, reject) => {
            server.once('error', reject);
            server.listen(requestedPort, '127.0.0.1', resolve);
        });
        return (server.address() as AddressInfo).port;
    };
    const ports = await Promise.all(handlers.map(handler => listen(toNodeHandler(handler), 0)));
    let next = 0;
    const gateway = {
        async fetch(request: Request): Promise<Response> {
            const index = next;
            next = (next + 1) % 2;
            const headers = new Headers(request.headers);
            headers.delete('host');
            // The body is buffered; fetch supplies framing for the next hop.
            headers.delete('content-length');
            headers.delete('transfer-encoding');
            const response = await fetch(`http://127.0.0.1:${ports[index]}${new URL(request.url).pathname}`, {
                method: request.method, headers,
                body: request.method === 'POST' ? await request.arrayBuffer() : undefined
            });
            const output = new Headers(response.headers);
            output.set('x-replica', ['A', 'B'][index]!);
            return new Response(response.body, { status: response.status, headers: output });
        }
    };
    const actual = await listen(toNodeHandler(gateway), port);
    console.log(JSON.stringify({ url: `http://127.0.0.1:${actual}/mcp` }));
    const shutdown = async (): Promise<void> => {
        await Promise.all(listeners.map(server => new Promise<void>((resolve, reject) => {
            server.close(error => error ? reject(error) : resolve());
            server.closeIdleConnections();
        })));
        await Promise.all(handlers.map(handler => handler.close()));
    };
    process.once('SIGINT', () => { void shutdown(); });
    process.once('SIGTERM', () => { void shutdown(); });
}
