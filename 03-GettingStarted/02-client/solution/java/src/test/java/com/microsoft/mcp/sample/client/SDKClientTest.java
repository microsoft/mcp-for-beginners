package com.microsoft.mcp.sample.client;

import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpTransportRequest;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import reactor.core.publisher.Flux;

import javax.tools.ToolProvider;
import java.net.URL;
import java.net.URLClassLoader;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class SDKClientTest {

    @Test
    void standaloneExampleCompilesAndUsesModernDiscovery(@TempDir Path output) throws Exception {
        var original = Path.of(System.getProperty("basedir"), "..", "..", "client_example_java.java");
        var source = output.resolve("StandaloneSDKClient.java");
        Files.writeString(source, Files.readString(original).replace("SDKClient", "StandaloneSDKClient"));
        var compiler = ToolProvider.getSystemJavaCompiler();
        assertNotNull(compiler, "Run this test with a full JDK");
        assertEquals(0, compiler.run(null, null, null, "-classpath",
                System.getProperty("java.class.path"), "-d", output.toString(), source.toString()));
        var methods = new ArrayList<String>();
        McpClientTransport transport = request -> {
            methods.add(request.method());
            assertEquals("2026-07-28", request.protocolVersion());
            Map<String, Object> result = switch (request.method()) {
                case "server/discover" -> Map.of("supportedVersions", List.of("2026-07-28"),
                        "capabilities", Map.of("tools", Map.of()), "ttlMs", 0, "cacheScope", "public",
                        "resultType", "complete");
                case "tools/list" -> Map.of("tools", List.of(), "ttlMs", 0,
                        "cacheScope", "public", "resultType", "complete");
                case "tools/call" -> Map.of("content", List.of(Map.of("type", "text", "text", "offline result")),
                        "isError", false, "resultType", "complete");
                default -> throw new AssertionError("Unexpected legacy method: " + request.method());
            };
            return Flux.just(new JSONRPCResponse("2.0", request.message().id(), result, null));
        };
        try (var loader = new URLClassLoader(new URL[] { output.toUri().toURL() }, getClass().getClassLoader())) {
            var example = loader.loadClass("com.microsoft.mcp.sample.client.StandaloneSDKClient");
            example.getMethod("run").invoke(example.getConstructor(McpClientTransport.class).newInstance(transport));
        }
        assertEquals("server/discover", methods.getFirst());
        assertEquals(5, methods.stream().filter("tools/call"::equals).count());
    }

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
