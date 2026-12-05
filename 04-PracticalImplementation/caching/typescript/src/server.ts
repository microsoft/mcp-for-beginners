// Serve the catalog over stdio for the documented client and MCP Inspector.
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import { buildServer, RequestLog } from './catalog.js';

const log = new RequestLog();
await serveStdio(() => buildServer(log), { legacy: 'reject' });
