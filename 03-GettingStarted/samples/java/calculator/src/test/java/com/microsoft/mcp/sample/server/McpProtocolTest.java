package com.microsoft.mcp.sample.server;

import dev.langchain4j.agent.tool.ToolExecutionRequest;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import org.junit.jupiter.api.Test;
import org.springframework.boot.SpringApplication;
import tools.jackson.databind.json.JsonMapper;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class McpProtocolTest {

    @Test
    void discoversAndCallsAllCalculatorToolsOverCurrentMcp() throws Exception {
        try (var application = SpringApplication.run(McpServerApplication.class, "--server.port=0")) {
            String endpoint = "http://127.0.0.1:" + application.getEnvironment().getProperty("local.server.port") + "/mcp";
            var client = McpClient.sync(HttpClientMcpTransport.builder(endpoint).build()).build();
            assertEquals(List.of("2026-07-28"), client.discover().supportedVersions());
            var tools = client.tools().list().tools();
            assertEquals(9, tools.size());
            assertEquals(tools, client.tools().list().tools());
            Map<String, Map<String, Object>> arguments = Map.of(
                    "add", Map.of("a", 5, "b", 3), "subtract", Map.of("a", 10, "b", 4),
                    "multiply", Map.of("a", 6, "b", 7), "divide", Map.of("a", 20, "b", 4),
                    "power", Map.of("base", 2, "exponent", 8), "squareRoot", Map.of("number", 16),
                    "modulus", Map.of("a", 10, "b", 3), "absolute", Map.of("number", -5.5), "help", Map.of());
            Map<String, String> expected = Map.of("add", "8.00", "subtract", "6.00", "multiply", "42.00",
                    "divide", "5.00", "power", "256.00", "squareRoot", "4.00", "modulus", "1.00",
                    "absolute", "5.50", "help", "8");
            for (var tool : tools) {
                var result = client.tool(tool).arguments(arguments.get(tool.name())).call();
                assertFalse(Boolean.TRUE.equals(result.isError()), tool.name());
                String text = ((TextContent) result.content().getFirst()).text();
                if (text.startsWith("\"")) {
                    text = JsonMapper.builder().build().readTree(text).asText();
                }
                assertTrue(text.replace(',', '.').endsWith(expected.get(tool.name())), tool.name());
            }
            assertTrue(client.resources().list().resources().isEmpty());
            assertTrue(client.prompts().list().prompts().isEmpty());
            var invalid = client.tool("divide").arguments(Map.of("a", 1, "b", 0)).call();
            assertTrue(((TextContent) invalid.content().getFirst()).text().contains("Cannot divide by zero"));
            var transport = StreamableHttpMcpTransport.builder()
                    .url(endpoint).build();
            try (var llmClient = new DefaultMcpClient.Builder()
                    .transport(transport).protocolVersion("2026-07-28")
                    .subscribeToToolListChanges(false).build()) {
                assertEquals(9, llmClient.listTools().size());
                for (var tool : tools) {
                    var result = llmClient.executeTool(ToolExecutionRequest.builder()
                            .id(tool.name()).name(tool.name())
                            .arguments(JsonMapper.builder().build().writeValueAsString(arguments.get(tool.name())))
                            .build());
                    assertFalse(result.isError(), tool.name());
                    assertFalse(result.resultText().isBlank(), tool.name());
                }
            }
        }
    }
}
