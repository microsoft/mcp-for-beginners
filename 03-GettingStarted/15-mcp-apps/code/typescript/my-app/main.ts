import { createServer as createHttpServer } from "node:http";
import { createMcpHandler, type McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";
import { createServer } from "./server.js";

export async function startStreamableHTTPServer(factory: () => McpServer): Promise<void> {
  const port = Number(process.env.PORT ?? 3001);
  const origins = new Set(["http://127.0.0.1:8080", "http://localhost:8080"]);
  const validHost = localhostHostValidation();
  const handler = toNodeHandler(createMcpHandler(factory, { legacy: "reject" }), { onerror: console.error });
  createHttpServer(async (req, res) => {
    if (!validHost(req, res)) return;
    const origin = req.headers.origin;
    if (origin && !origins.has(origin)) { res.writeHead(403).end("Forbidden origin"); return; }
    if (origin) {
      res.setHeader("Access-Control-Allow-Origin", origin);
      res.setHeader("Vary", "Origin");
      res.setHeader("Access-Control-Expose-Headers", "MCP-Protocol-Version");
    }
    if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
    if (req.method === "OPTIONS") {
      res.writeHead(204, {
        "Access-Control-Allow-Methods": "POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type, Authorization, Accept, MCP-Protocol-Version, Mcp-Method, Mcp-Name",
      }).end();
      return;
    }
    await handler(req, res);
  }).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
}

export async function startStdioServer(factory: () => McpServer): Promise<void> {
  serveStdio(factory, { legacy: "reject", onerror: console.error });
}

if (process.argv.includes("--stdio")) {
  await startStdioServer(createServer);
} else {
  await startStreamableHTTPServer(createServer);
}
