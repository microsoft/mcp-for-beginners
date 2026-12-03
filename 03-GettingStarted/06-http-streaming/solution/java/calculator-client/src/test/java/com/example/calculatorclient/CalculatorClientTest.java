package com.example.calculatorclient;

import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import org.junit.jupiter.api.Test;
import reactor.core.publisher.Flux;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class CalculatorClientTest {

    @Test
    void invokesCalculateWithTheCurrentProtocolAndExpectedArguments() {
        McpClientTransport transport = request -> {
            assertEquals("2026-07-28", request.protocolVersion());
            assertEquals("tools/call", request.method());
            assertEquals("calculate", request.name());
            assertEquals(Map.of("a", 7, "b", 5, "op", "mul"),
                    ((Map<?, ?>) request.message().params()).get("arguments"));
            return Flux.just(new JSONRPCResponse("2.0", request.message().id(),
                    Map.of("resultType", "complete", "isError", false,
                            "content", List.of(Map.of("type", "text", "text", "35.0"))), null));
        };
        var result = CalculatorClientApplication.calculate(McpClient.sync(transport).build());
        assertFalse(Boolean.TRUE.equals(result.isError()));
        assertEquals("35.0", ((TextContent) result.content().getFirst()).text());
    }
}
