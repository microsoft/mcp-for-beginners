package com.example.mcp;

import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpHttpRequestCustomizer;
import org.junit.jupiter.api.Test;
import org.springframework.boot.SpringApplication;
import tools.jackson.databind.json.JsonMapper;

import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class OAuthMcpProtocolTest {

    @Test
    void obtainsResourceBoundTokenAndCallsTheProtectedMcpTool() throws Exception {
        String secret = UUID.randomUUID().toString();
        try (var application = SpringApplication.run(Application.class, "--server.port=0",
                "--demo.oauth.client-secret=" + secret);
                var http = HttpClient.newHttpClient()) {
            String base = "http://127.0.0.1:" + application.getEnvironment().getProperty("local.server.port");
            var json = JsonMapper.builder().build();
            var unauthorized = http.send(HttpRequest.newBuilder(URI.create(base + "/mcp"))
                    .POST(HttpRequest.BodyPublishers.ofString("{}")).build(), HttpResponse.BodyHandlers.ofString());
            assertEquals(401, unauthorized.statusCode());
            assertTrue(unauthorized.headers().firstValue("WWW-Authenticate").orElseThrow().contains("resource_metadata"));
            var metadata = http.send(HttpRequest.newBuilder(URI.create(base + "/.well-known/oauth-protected-resource"))
                    .GET().build(), HttpResponse.BodyHandlers.ofString());
            assertEquals(200, metadata.statusCode());
            String resource = json.readTree(metadata.body()).path("resource").asText();
            assertEquals("http://127.0.0.1:8081/mcp", resource);
            String credentials = Base64.getEncoder().encodeToString(("mcp-client:" + secret).getBytes(StandardCharsets.UTF_8));
            var tokenRequest = HttpRequest.newBuilder(URI.create(base + "/oauth2/token"))
                    .header("Authorization", "Basic " + credentials)
                    .header("Content-Type", "application/x-www-form-urlencoded");
            var tokenResponse = http.send(tokenRequest.POST(HttpRequest.BodyPublishers.ofString(
                    "grant_type=client_credentials&scope=mcp.access&resource="
                            + URLEncoder.encode(resource, StandardCharsets.UTF_8))).build(),
                    HttpResponse.BodyHandlers.ofString());
            assertEquals(200, tokenResponse.statusCode(),
                    json.readTree(tokenResponse.body()).path("error").asText() + ":"
                            + json.readTree(tokenResponse.body()).path("error_description").asText());
            String token = json.readTree(tokenResponse.body()).path("access_token").asText();
            assertFalse(token.isBlank());
            var transport = HttpClientMcpTransport.builder(base + "/mcp")
                    .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                            (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
                    .build();
            var client = McpClient.sync(transport).build();
            assertEquals(List.of("2026-07-28"), client.discover().supportedVersions());
            assertEquals(List.of("hello"), client.tools().list().tools().stream().map(t -> t.name()).toList());
            var greeting = client.tool("hello").arguments(Map.of()).call();
            assertFalse(Boolean.TRUE.equals(greeting.isError()));
            assertEquals("Hello from MCP OAuth2 Demo!",
                    json.readTree(((TextContent) greeting.content().getFirst()).text()).asText());
            assertTrue(client.resources().list().resources().isEmpty());
            assertTrue(client.prompts().list().prompts().isEmpty());

            for (String version : List.of("2026-07-28", "1900-01-01")) {
                var meta = Map.of("io.modelcontextprotocol/protocolVersion", version,
                        "io.modelcontextprotocol/clientCapabilities", Map.of(),
                        "io.modelcontextprotocol/clientInfo", Map.of("name", "wire-test", "version", "1.0"));
                String body = json.writeValueAsString(Map.of("jsonrpc", "2.0", "id", 1,
                        "method", "tools/list", "params", Map.of("_meta", meta)));
                var request = HttpRequest.newBuilder(URI.create(base + "/mcp"))
                        .header("Authorization", "Bearer " + token)
                        .header("Content-Type", "application/json")
                        .header("Accept", "application/json, text/event-stream")
                        .header("MCP-Protocol-Version", version).header("Mcp-Method", "tools/list")
                        .POST(HttpRequest.BodyPublishers.ofString(body));
                var response = http.send(request.build(), HttpResponse.BodyHandlers.ofString());
                var payload = json.readTree(response.body());
                assertTrue(response.headers().firstValue("Mcp-Session-Id").isEmpty());
                if (version.equals("2026-07-28")) {
                    assertEquals("complete", payload.path("result").path("resultType").asText());
                    assertTrue(payload.path("result").has("ttlMs"));
                    assertEquals(403, http.send(request.header("Origin", "https://example.invalid").build(),
                            HttpResponse.BodyHandlers.discarding()).statusCode());
                } else {
                    assertEquals(-32022, payload.path("error").path("code").asInt());
                }
            }
            assertEquals(405, http.send(HttpRequest.newBuilder(URI.create(base + "/mcp"))
                    .header("Authorization", "Bearer " + token).GET().build(),
                    HttpResponse.BodyHandlers.discarding()).statusCode());

            var wrongResource = http.send(tokenRequest.POST(HttpRequest.BodyPublishers.ofString(
                    "grant_type=client_credentials&scope=mcp.access&resource=https%3A%2F%2Fexample.invalid")).build(),
                    HttpResponse.BodyHandlers.ofString());
            assertEquals(400, wrongResource.statusCode());
            assertEquals("invalid_target", json.readTree(wrongResource.body()).path("error").asText());
        }
    }
}
