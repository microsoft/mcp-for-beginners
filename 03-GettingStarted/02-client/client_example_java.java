package com.microsoft.mcp.sample.client;

import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;

/** Standalone copy of the tested modern Java solution client. */
public class SDKClient {
    public static void main(String[] args) {
        var endpoint = args.length > 0 ? args[0] : "http://127.0.0.1:8080/mcp";
        var transport = HttpClientMcpTransport.builder(endpoint).build();
        new SDKClient(transport).run();
    }

    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        ListToolsResult tools = client.tools().list();
        System.out.println("Available tools = " + tools);
        for (String name : new String[] { "add", "subtract", "multiply", "divide" }) {
            CallToolResult result = client.tool(name).arguments(Map.of("a", 8.0, "b", 4.0)).call();
            System.out.println(name + " = " + result);
        }
        System.out.println("Help = " + client.tool("help").arguments(Map.of()).call());
    }
}
