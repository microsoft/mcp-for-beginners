package com.microsoft.mcp.sample.stateless;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;

import io.modelcontextprotocol.client.transport.ServerParameters;
import io.modelcontextprotocol.modern.JsonRpc.JSONRPCRequest;
import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse;
import io.modelcontextprotocol.modern.McpSchema;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.DiscoverResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.McpSyncClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpHttpRequestCustomizer;
import io.modelcontextprotocol.modern.client.transport.McpTransportRequest;
import io.modelcontextprotocol.modern.client.transport.StdioMcpClientTransport;

/**
 * Discovers a stdio server it launches, or calls the round-robin HTTP endpoint with
 * {@code --url}.
 */
public final class StatelessClient {

	static final String VERSION = "2026-07-28";

	private static final Implementation CLIENT_INFO = Implementation.builder("stateless-java-client", "1.0.0")
		.build();

	private StatelessClient() {
	}

	public static void main(String[] args) throws Exception {
		String url = null;
		for (int i = 0; i < args.length; i++) {
			if ("--url".equals(args[i])) {
				url = args[++i];
			}
			else {
				throw new IllegalArgumentException("Unknown argument: " + args[i]);
			}
		}
		if (url != null) {
			run(HttpClientMcpTransport.builder(url)
				.requestCustomizer(McpHttpRequestCustomizer
					.fromSync((request, headers, context) -> headers.set("Authorization", "Bearer local-alice")))
				.build());
			return;
		}
		try (StdioMcpClientTransport transport = StdioMcpClientTransport.builder(serverCommand())
			.stderrConsumer(System.err::println)
			.start()) {
			run(transport);
		}
	}

	static void run(McpClientTransport transport) {
		McpSyncClient client = McpClient.sync(transport).clientInfo(CLIENT_INFO).build();
		// The client caches discovery only for a positive ttlMs, so this is on the wire.
		DiscoverResult discovery = client.discover();
		if (!discovery.supportedVersions().contains(VERSION)) {
			throw new IllegalStateException("No compatible modern version; no legacy fallback");
		}
		System.out.println("Discovered " + VERSION + ": " + discovery.resultType());

		int code = unsupportedVersionCode(transport);
		if (code != McpSchema.ErrorCodes.UNSUPPORTED_PROTOCOL_VERSION) {
			throw new IllegalStateException("Expected -32022 for an unsupported version, got " + code);
		}
		System.out.println("Unsupported version rejected: " + code);

		// Retry a read-only probe, never blindly retry a side effect.
		client.discover();
		ListToolsResult tools = client.tools().list();
		System.out.println("Cache hints: ttlMs=" + tools.ttlMs() + ", cacheScope="
				+ tools.cacheScope().name().toLowerCase(Locale.ROOT));

		CallToolResult basket = client.tool("create_basket").call();
		Map<?, ?> created = structured(basket);
		CallToolResult result = client.tool("add_document")
			.arguments(Map.of("basket_id", created.get("basket_id"), "document", "guide"))
			.call();
		Map<?, ?> added = structured(result);
		System.out.println("Created on " + created.get("replica") + "; continued on " + added.get("replica"));
		List<String> documents = new ArrayList<>();
		((List<?>) added.get("documents")).forEach(document -> documents.add(String.valueOf(document)));
		System.out.println("Documents: " + String.join(", ", documents));
	}

	/**
	 * The SDK client always sends its own version, so the unsupported-version probe goes
	 * through the transport with a hand-built request envelope.
	 */
	private static int unsupportedVersionCode(McpClientTransport transport) {
		String unsupported = "1900-01-01";
		Map<String, Object> meta = Map.of(McpSchema.MetaKeys.PROTOCOL_VERSION, unsupported,
				McpSchema.MetaKeys.CLIENT_CAPABILITIES, Map.of(), McpSchema.MetaKeys.CLIENT_INFO,
				Map.of("name", CLIENT_INFO.name(), "version", CLIENT_INFO.version()));
		JSONRPCRequest request = new JSONRPCRequest(McpSchema.METHOD_SERVER_DISCOVER, "unsupported-version",
				Map.of("_meta", meta));
		JSONRPCResponse response = transport.exchange(McpTransportRequest.builder(request, unsupported).build())
			.ofType(JSONRPCResponse.class)
			.blockLast();
		if (response == null || response.error() == null) {
			throw new IllegalStateException("Server accepted an unsupported version");
		}
		return response.error().code();
	}

	private static Map<?, ?> structured(CallToolResult result) {
		if (Boolean.TRUE.equals(result.isError()) || !(result.structuredContent() instanceof Map<?, ?> map)) {
			throw new IllegalStateException(String.valueOf(result.content()));
		}
		return map;
	}

	/** Runs the sibling server jar, or the server class when not packaged. */
	private static ServerParameters serverCommand() throws Exception {
		String java = Path.of(System.getProperty("java.home"), "bin", "java").toString();
		Path self = Path.of(StatelessClient.class.getProtectionDomain().getCodeSource().getLocation().toURI());
		Path serverJar = self.resolveSibling("server.jar");
		if (Files.isRegularFile(self) && Files.isRegularFile(serverJar)) {
			return ServerParameters.builder(java).args("-jar", serverJar.toString()).build();
		}
		return ServerParameters.builder(java)
			.args("-cp", System.getProperty("java.class.path"), StatelessServer.class.getName())
			.build();
	}

}
