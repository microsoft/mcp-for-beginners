package com.microsoft.mcp.sample.client;

import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpTransportRequest;
import org.junit.jupiter.api.Test;
import reactor.core.publisher.Flux;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class SDKClientTest {

    @Test
    void discoversThenCallsAllNineToolsWithCurrentPerRequestMetadata() {
        var requests = new ArrayList<McpTransportRequest>();
        var names = List.of("add", "subtract", "multiply", "divide", "power", "squareRoot",
                "modulus", "absolute", "help");
        McpClientTransport transport = request -> {
            requests.add(request);
            Map<String, Object> result = switch (request.method()) {
                case "server/discover" -> Map.of("supportedVersions", List.of("2026-07-28"),
                        "capabilities", Map.of("tools", Map.of()), "ttlMs", 0, "cacheScope", "public",
                        "resultType", "complete");
                case "tools/list" -> Map.of("tools", names.stream().map(name -> Map.of("name", name,
                        "inputSchema", Map.of("type", "object"))).toList(),
                        "ttlMs", 0, "cacheScope", "public", "resultType", "complete");
                case "tools/call" -> Map.of("content", List.of(Map.of("type", "text", "text", "offline result")),
                        "isError", false, "resultType", "complete");
                default -> throw new AssertionError("Unexpected legacy method: " + request.method());
            };
            return Flux.just(new JSONRPCResponse("2.0", request.message().id(), result, null));
        };
        new SDKClient(transport).run();
        assertEquals("server/discover", requests.getFirst().method());
        assertEquals(names.stream().sorted().toList(), requests.stream()
                .filter(request -> request.method().equals("tools/call"))
                .map(McpTransportRequest::name).sorted().toList());
        assertTrue(requests.stream().allMatch(request -> request.protocolVersion().equals("2026-07-28")));
    }
}
