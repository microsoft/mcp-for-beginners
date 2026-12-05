// Serve the catalog over stdio for the documented client and MCP Inspector.
import {
    isJSONRPCRequest, PROTOCOL_VERSION_META_KEY, UnsupportedProtocolVersionError,
    type JSONRPCMessage, type Transport, type TransportSendOptions
} from '@modelcontextprotocol/server';
import { serveStdio, StdioServerTransport } from '@modelcontextprotocol/server/stdio';
import { buildServer, RequestLog } from './catalog.js';

// SDK 2.4.0 checks the opening version only; validate every later request too.
const MODERN_VERSIONS = ['2026-07-28'];
class VersionCheckedStdio implements Transport {
    private readonly inner = new StdioServerTransport();
    onmessage?: Transport['onmessage'];
    onclose?: () => void;
    onerror?: (error: Error) => void;

    async start(): Promise<void> {
        this.inner.onclose = () => this.onclose?.();
        this.inner.onerror = error => this.onerror?.(error);
        this.inner.onmessage = (message: JSONRPCMessage) => {
            const meta = isJSONRPCRequest(message)
                ? (message.params as { _meta?: Record<string, unknown> } | undefined)?._meta : undefined;
            const requested = meta?.[PROTOCOL_VERSION_META_KEY];
            if (isJSONRPCRequest(message) && typeof requested === 'string' && !MODERN_VERSIONS.includes(requested)) {
                const error = new UnsupportedProtocolVersionError({ supported: MODERN_VERSIONS, requested });
                void this.inner.send({
                    jsonrpc: '2.0', id: message.id, error: { code: error.code, message: error.message, data: error.data }
                }).catch(failure => this.onerror?.(failure as Error));
                return;
            }
            this.onmessage?.(message);
        };
        await this.inner.start();
    }

    send(message: JSONRPCMessage, _options?: TransportSendOptions): Promise<void> {
        return this.inner.send(message);
    }

    close(): Promise<void> {
        return this.inner.close();
    }
}

const log = new RequestLog();
await serveStdio(() => buildServer(log), { legacy: 'reject', transport: new VersionCheckedStdio() });
