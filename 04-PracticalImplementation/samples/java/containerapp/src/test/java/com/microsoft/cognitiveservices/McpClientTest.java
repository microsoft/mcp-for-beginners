package com.microsoft.cognitiveservices;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sun.net.httpserver.HttpServer;
import dev.langchain4j.agent.tool.ToolExecutionRequest;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.util.concurrent.ArrayBlockingQueue;

import static org.junit.jupiter.api.Assertions.*;

class McpClientTest {

    @Test
    void calculatorConnectionUsesCurrentMcpWithoutCloudCredentials() throws Exception {
        var requests = new ArrayBlockingQueue<JsonNode>(16);
        var methods = new ArrayBlockingQueue<String>(16);
        var names = new ArrayBlockingQueue<String>(16);
        var mapper = new ObjectMapper();
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/mcp", exchange -> {
            var request = mapper.readTree(exchange.getRequestBody());
            requests.add(request);
            methods.add(String.valueOf(exchange.getRequestHeaders().getFirst("Mcp-Method")));
            names.add(String.valueOf(exchange.getRequestHeaders().getFirst("Mcp-Name")));
            var result = mapper.createObjectNode().put("resultType", "complete");
            switch (request.path("method").asText()) {
                case "server/discover" -> {
                    result.putArray("supportedVersions").add("2026-07-28");
                    result.putObject("capabilities").putObject("tools");
                    result.put("ttlMs", 0).put("cacheScope", "public");
                }
                case "tools/list" -> {
                    var tool = result.putArray("tools").addObject().put("name", "add").put("description", "Add");
                    tool.putObject("inputSchema").put("type", "object");
                    result.put("ttlMs", 0).put("cacheScope", "public");
                }
                case "tools/call" -> result.putArray("content").addObject().put("type", "text").put("text", "8");
                default -> throw new IllegalStateException("Unexpected legacy method: " + request.path("method"));
            }
            var response = mapper.createObjectNode().put("jsonrpc", "2.0");
            response.set("id", request.get("id"));
            response.set("result", result);
            byte[] body = mapper.writeValueAsBytes(response);
            exchange.getResponseHeaders().set("Content-Type", "application/json");
            exchange.sendResponseHeaders(200, body.length);
            try (var output = exchange.getResponseBody()) {
                output.write(body);
            }
        });
        server.start();
        try (var client = LangChain4jClient.createMcpClient(
                "http://127.0.0.1:" + server.getAddress().getPort() + "/mcp")) {
            assertEquals("add", client.listTools().getFirst().name());
            var result = client.executeTool(ToolExecutionRequest.builder()
                    .id("test").name("add").arguments("{\"a\":5,\"b\":3}").build());
            assertFalse(result.isError());
            assertEquals("8", result.resultText());
            assertEquals("server/discover", requests.peek().path("method").asText());
            for (var request : requests) {
                assertEquals(request.path("method").asText(), methods.remove());
                assertEquals(request.path("params").path("name").asText("null"), names.remove());
                assertEquals("2026-07-28", request.path("params").path("_meta")
                        .path("io.modelcontextprotocol/protocolVersion").asText());
            }
        } finally {
            server.stop(0);
        }
    }
}
