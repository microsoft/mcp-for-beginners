package com.microsoft.mcp.sample.stateless;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.List;
import java.util.Map;

import io.modelcontextprotocol.modern.McpSchema.CacheScope;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.DiscoverResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.McpSyncClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpHttpRequestCustomizer;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;

class StatelessServerTest {

	private static StatelessServer.Deployment deployment;

	@BeforeAll
	static void start() throws Exception {
		deployment = StatelessServer.serveHttp(0);
	}

	@AfterAll
	static void stop() throws Exception {
		deployment.close();
	}

	private static McpSyncClient client(String owner) {
		return McpClient
			.sync(HttpClientMcpTransport.builder(deployment.url())
				.requestCustomizer(McpHttpRequestCustomizer
					.fromSync((request, headers, context) -> headers.set("Authorization", "Bearer local-" + owner)))
				.build())
			.clientInfo(Implementation.builder("stateless-test", "1.0.0").build())
			.build();
	}

	@Test
	void discoveryAndToolListingCarryCacheHints() {
		McpSyncClient alice = client("alice");
		DiscoverResult discovery = alice.discover();
		assertTrue(discovery.supportedVersions().contains(StatelessClient.VERSION));
		assertEquals("complete", discovery.resultType());

		ListToolsResult first = alice.tools().list();
		ListToolsResult second = alice.tools().list();
		assertEquals(0L, first.ttlMs());
		assertEquals(CacheScope.PRIVATE, first.cacheScope());
		List<String> names = first.tools().stream().map(Tool::name).toList();
		assertEquals(List.of("create_basket", "add_document"), names);
		assertEquals(names, second.tools().stream().map(Tool::name).toList());
	}

	@Test
	void handleIsBoundToTheCallerAcrossReplicas() {
		McpSyncClient alice = client("alice");
		Map<?, ?> basket = (Map<?, ?>) alice.tool("create_basket").call().structuredContent();
		Map<String, Object> arguments = Map.of("basket_id", basket.get("basket_id"), "document", "guide");

		CallToolResult added = alice.tool("add_document").arguments(arguments).call();
		Map<?, ?> result = (Map<?, ?>) added.structuredContent();
		assertEquals(List.of("guide"), result.get("documents"));
		assertNotEquals(basket.get("replica"), result.get("replica"));

		CallToolResult stolen = client("bob").tool("add_document").arguments(arguments).call();
		assertEquals(Boolean.TRUE, stolen.isError());

		CallToolResult path = alice.tool("add_document")
			.arguments(Map.of("basket_id", basket.get("basket_id"), "document", "../private.txt"))
			.call();
		assertEquals(Boolean.TRUE, path.isError());
	}

	@Test
	void onlyLoopbackOriginsAreAccepted() throws Exception {
		try (HttpClient http = HttpClient.newHttpClient()) {
			for (String origin : List.of("http://localhost", "http://127.0.0.1")) {
				HttpRequest request = HttpRequest.newBuilder(URI.create(deployment.url()))
					.header("Origin", origin)
					.header("Authorization", "Bearer local-alice")
					.header("Content-Type", "application/json")
					.POST(HttpRequest.BodyPublishers.ofString("{}"))
					.build();
				HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString());
				assertNotEquals(403, response.statusCode(), "Origin: '" + origin + "'");
			}
			for (String origin : List.of("", "http://example.test", "http://localhost.example", "http://localhost/")) {
				HttpRequest request = HttpRequest.newBuilder(URI.create(deployment.url()))
					.header("Origin", origin)
					.header("Authorization", "Bearer local-alice")
					.header("Content-Type", "application/json")
					.POST(HttpRequest.BodyPublishers.ofString("{}"))
					.build();
				HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString());
				assertEquals(403, response.statusCode(), "Origin: '" + origin + "'");
			}
		}
	}

}
