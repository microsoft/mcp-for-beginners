package com.example.calculatorserver;

import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import org.junit.jupiter.api.Test;
import org.springframework.boot.SpringApplication;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class StreamingProtocolTest {

    @Test
    void streamsProgressThenAnMcpResultForEveryOperation() {
        try (var application = SpringApplication.run(CalculatorServerApplication.class, "--server.port=0")) {
            String endpoint = "http://127.0.0.1:" + application.getEnvironment().getProperty("local.server.port") + "/mcp";
            var client = McpClient.sync(HttpClientMcpTransport.builder(endpoint).build()).build();
            assertEquals(List.of("2026-07-28"), client.discover().supportedVersions());
            assertEquals(List.of("calculate"), client.tools().list().tools().stream().map(t -> t.name()).toList());
            for (var operation : Map.of("add", "12.0", "sub", "2.0", "mul", "35.0", "div", "1.4").entrySet()) {
                var progress = new ArrayList<Double>();
                var result = client.tool("calculate")
                        .arguments(Map.of("a", 7, "b", 5, "op", operation.getKey()))
                        .progress(event -> progress.add(event.progress()))
                        .call();
                assertFalse(Boolean.TRUE.equals(result.isError()));
                assertEquals(operation.getValue(), ((TextContent) result.content().getFirst()).text());
                assertEquals(List.of(0.0, 1.0), progress);
            }
            assertTrue(client.resources().list().resources().isEmpty());
            assertTrue(client.prompts().list().prompts().isEmpty());
            for (var arguments : List.of(Map.<String, Object>of("a", 1, "b", 0, "op", "div"),
                    Map.<String, Object>of("a", 1, "b", 2, "op", "unknown"))) {
                var error = client.tool("calculate").arguments(arguments).call();
                assertTrue(Boolean.TRUE.equals(error.isError()));
            }
        }
    }
}
