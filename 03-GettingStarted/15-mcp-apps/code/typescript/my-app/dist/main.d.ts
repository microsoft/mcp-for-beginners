import { type McpServer } from "@modelcontextprotocol/server";
export declare function startStreamableHTTPServer(factory: () => McpServer): Promise<void>;
export declare function startStdioServer(factory: () => McpServer): Promise<void>;
