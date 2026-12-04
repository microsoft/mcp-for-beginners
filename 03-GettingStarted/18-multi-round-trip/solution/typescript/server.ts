import { AsyncLocalStorage } from 'node:async_hooks';
import { randomBytes } from 'node:crypto';
import { createServer } from 'node:http';
import type { AddressInfo } from 'node:net';
import {
    acceptedContent, createMcpHandler, createRequestStateCodec, inputRequired,
    inputResponse, ProtocolError, McpServer
} from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import { toNodeHandler } from '@modelcontextprotocol/node';
import * as z from 'zod/v4';

const caller = new AsyncLocalStorage<string>();
const tokens = new Map([['Bearer local-alice', 'alice'], ['Bearer local-bob', 'bob']]);
const schema = z.object({ style: z.enum(['brief', 'detailed']) });
const ttlSeconds = Number(process.env.SAMPLE_STATE_TTL_SECONDS ?? '600');
if (!(ttlSeconds > 0 && ttlSeconds <= 600)) throw new Error('State TTL must be between 0 and 600 seconds');
type State = { topic: string; tool: 'preview_note' };
const codec = createRequestStateCodec<State>({
    key: randomBytes(32), ttlSeconds,
    bind: ctx => `${ctx.mcpReq.method}\0${caller.getStore() ?? 'local-process'}`
});
const result = (text: string, isError = false) => ({ content: [{ type: 'text' as const, text }], isError });

function buildServer(): McpServer {
    const server = new McpServer({ name: 'Note preview', version: '1.0.0' }, {
        requestState: { verify: codec.verify }
    });
    server.registerTool('preview_note', {
        description: 'Preview a note after the user chooses brief or detailed; saves nothing.',
        inputSchema: z.object({ topic: z.string().min(1).max(80) })
    }, async ({ topic }, ctx) => {
        const state = ctx.mcpReq.requestState<State>();
        if (state) {
            if (state.topic !== topic || state.tool !== 'preview_note') {
                throw new ProtocolError(-32602, 'Invalid or expired requestState');
            }
            const response = inputResponse(ctx.mcpReq.inputResponses, 'style');
            if (response.kind === 'elicit') {
                if (response.action === 'decline' || response.action === 'cancel') {
                    return result(`${response.action}: no note generated`, true);
                }
                const answer = acceptedContent(ctx.mcpReq.inputResponses, 'style', schema);
                if (!answer) return result('Invalid style; choose brief or detailed', true);
                return result(`${answer.style} note about ${topic}`);
            }
        }
        return inputRequired({
            inputRequests: { style: inputRequired.elicit({
                message: `Choose a style for a note about ${topic}.`, requestedSchema: schema
            }) },
            requestState: await codec.mint({ topic, tool: 'preview_note' }, ctx)
        });
    });
    return server;
}

if (!process.argv.includes('--http')) {
    await serveStdio(buildServer, { legacy: 'reject' });
} else {
    const portIndex = process.argv.indexOf('--port');
    const port = portIndex < 0 ? 8018 : Number(process.argv[portIndex + 1]);
    const handler = createMcpHandler(buildServer, { legacy: 'reject' });
    const nodeHandler = toNodeHandler(handler);
    const server = createServer((req, res) => {
        if (!['localhost', '127.0.0.1'].includes(req.headers.host?.split(':')[0] ?? '') || 'origin' in req.headers) {
            res.writeHead(403).end('Local non-browser clients only');
            return;
        }
        const principal = tokens.get(req.headers.authorization ?? '');
        if (!principal) {
            res.writeHead(401).end('Use a documented local teaching credential');
            return;
        }
        caller.run(principal, () => { void nodeHandler(req, res); });
    });
    server.listen(port, '127.0.0.1', () => {
        console.log(JSON.stringify({ url: `http://127.0.0.1:${(server.address() as AddressInfo).port}/mcp` }));
    });
    const shutdown = (): void => {
        server.close(error => {
            if (error) throw error;
            void handler.close();
        });
        server.closeIdleConnections();
    };
    process.once('SIGINT', shutdown);
    process.once('SIGTERM', shutdown);
}
