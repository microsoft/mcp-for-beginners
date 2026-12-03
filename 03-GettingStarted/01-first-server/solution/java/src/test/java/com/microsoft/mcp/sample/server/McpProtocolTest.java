package com.microsoft.mcp.sample.server;

import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import org.springframework.boot.SpringApplication;
import org.springframework.context.ConfigurableApplicationContext;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class McpProtocolTest {

    private static ConfigurableApplicationContext application;
    private static String endpoint;
    private final JsonMapper json = JsonMapper.builder().build();

    @BeforeAll
    static void startServer() {
        application = SpringApplication.run(McpServerApplication.class, "--server.port=0");
        endpoint = "http://127.0.0.1:" + application.getEnvironment().getProperty("local.server.port") + "/mcp";
    }

    @AfterAll
    static void stopServer() {
        if (application != null) {
            application.close();
        }
    }

    @Test
    void officialClientDiscoversAndCallsEveryToolWithoutAHandshake() {
        var client = McpClient.sync(HttpClientMcpTransport.builder(endpoint).build()).build();
        assertEquals(List.of("2026-07-28"), client.discover().supportedVersions());
        var tools = client.tools().list().tools();
        assertEquals(9, tools.size());
        assertEquals(tools, client.tools().list().tools());
        Map<String, Map<String, Object>> arguments = Map.of(
                "add", Map.of("a", 5, "b", 3),
                "subtract", Map.of("a", 10, "b", 4),
                "multiply", Map.of("a", 6, "b", 7),
                "divide", Map.of("a", 20, "b", 4),
                "power", Map.of("base", 2, "exponent", 8),
                "squareRoot", Map.of("number", 16),
                "modulus", Map.of("a", 10, "b", 3),
                "absolute", Map.of("number", -5.5),
                "help", Map.of());
        for (var tool : tools) {
            var result = client.tool(tool).arguments(arguments.get(tool.name())).call();
            assertFalse(Boolean.TRUE.equals(result.isError()), tool.name());
            assertFalse(((TextContent) result.content().getFirst()).text().isBlank(), tool.name());
        }
        assertTrue(client.resources().list().resources().isEmpty());
        assertTrue(client.prompts().list().prompts().isEmpty());
        var invalid = client.tool("divide").arguments(Map.of("a", 1, "b", 0)).call();
        assertTrue(((TextContent) invalid.content().getFirst()).text().contains("Cannot divide by zero"));
    }

    @Test
    void wireResultsCarryDiscriminatorsAndCachePolicy() throws Exception {
        for (String method : List.of("server/discover", "tools/list", "resources/list", "prompts/list")) {
            var response = post(method, "2026-07-28", null);
            assertEquals(200, response.statusCode(), response.body());
            assertTrue(response.headers().firstValue("Mcp-Session-Id").isEmpty());
            JsonNode result = json.readTree(response.body()).path("result");
            assertEquals("complete", result.path("resultType").asText(), response.body());
            assertTrue(result.has("ttlMs"), response.body());
            assertTrue(result.has("cacheScope"), response.body());
        }
        var mismatch = post("tools/list", "1900-01-01", null);
        assertEquals(-32022, json.readTree(mismatch.body()).path("error").path("code").asInt());
        assertEquals(403, post("tools/list", "2026-07-28", "https://example.invalid").statusCode());
        try (var http = HttpClient.newHttpClient()) {
            assertEquals(405, http.send(HttpRequest.newBuilder(URI.create(endpoint)).GET().build(),
                    HttpResponse.BodyHandlers.ofString()).statusCode());
        }
    }

    private HttpResponse<String> post(String method, String version, String origin) throws Exception {
        String body = json.writeValueAsString(Map.of("jsonrpc", "2.0", "id", 1, "method", method,
                "params", Map.of("_meta", Map.of("io.modelcontextprotocol/protocolVersion", version,
                        "io.modelcontextprotocol/clientCapabilities", Map.of(),
                        "io.modelcontextprotocol/clientInfo", Map.of("name", "wire-test", "version", "1.0")))));
        var request = HttpRequest.newBuilder(URI.create(endpoint))
                .header("Content-Type", "application/json")
                .header("Accept", "application/json, text/event-stream")
                .header("MCP-Protocol-Version", version)
                .header("Mcp-Method", method)
                .POST(HttpRequest.BodyPublishers.ofString(body));
        if (origin != null) {
            request.header("Origin", origin);
        }
        try (var http = HttpClient.newHttpClient()) {
            return http.send(request.build(), HttpResponse.BodyHandlers.ofString());
        }
    }
}
