package com.microsoft.mcp.sample.stateless;

import java.security.SecureRandom;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Base64;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Supplier;

import io.modelcontextprotocol.modern.McpSchema.CallToolOutcome;
import io.modelcontextprotocol.modern.McpSchema.CallToolRequest;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;

/**
 * The two basket tools. Each request carries everything the server needs: the caller
 * comes from the transport, and the basket comes from a server-issued handle argument.
 */
final class BasketTools implements McpSyncToolRepository {

	/** Transport-context key for the authenticated caller (set by {@link LocalBoundary}). */
	static final String CALLER_KEY = "com.microsoft.mcp.sample.stateless/caller";

	/** Stdio has no headers, so the caller is the local process that launched the server. */
	static final String LOCAL_PROCESS = "local-process";

	static final Map<String, String> DOCUMENTS = Map.of("guide",
			"Pass document keys explicitly; the server controls access.");

	/** Shared application storage. A separate-process fleet needs a database. */
	static final class Store {

		private static final long TTL_NANOS = Duration.ofSeconds(300).toNanos();

		private static final int MAX_BASKETS = 100;

		private record Basket(String owner, long expiresAt, List<String> documents) {
		}

		private final Map<String, Basket> baskets = new HashMap<>();

		private final SecureRandom random = new SecureRandom();

		synchronized String create(String owner) {
			long now = System.nanoTime();
			this.baskets.values().removeIf(basket -> basket.expiresAt() - now <= 0);
			if (this.baskets.size() >= MAX_BASKETS) {
				throw new ToolFailure("Basket limit reached; wait for expiry");
			}
			byte[] bytes = new byte[24];
			this.random.nextBytes(bytes);
			String handle = Base64.getUrlEncoder().withoutPadding().encodeToString(bytes);
			this.baskets.put(handle, new Basket(owner, now + TTL_NANOS, new ArrayList<>()));
			return handle;
		}

		synchronized List<String> add(String handle, String owner, String document) {
			Basket basket = this.baskets.get(handle);
			if (basket == null || !basket.owner().equals(owner) || basket.expiresAt() - System.nanoTime() <= 0) {
				throw new ToolFailure("Basket unavailable");
			}
			if (!DOCUMENTS.containsKey(document)) {
				throw new ToolFailure("Unknown document key; choose guide");
			}
			// Idempotent addition makes a lost-response retry safe.
			if (!basket.documents().contains(document)) {
				basket.documents().add(document);
			}
			return List.copyOf(basket.documents());
		}

	}

	/** A tool failure the model should see: returned as an {@code isError} result. */
	private static final class ToolFailure extends RuntimeException {

		private static final long serialVersionUID = 1L;

		ToolFailure(String message) {
			super(message, null, false, false);
		}

	}

	private static final Map<String, Object> STRING = Map.of("type", "string");

	private final Map<String, McpSyncTool> tools = new LinkedHashMap<>();

	BasketTools(Store store, String replica) {
		McpSyncTool create = McpSyncTool.of(
				Tool.builder("create_basket", json("type", "object", "properties", Map.of()))
					.description("Create a short-lived basket belonging to the current caller.")
					.outputSchema(objectSchema("basket_id", "replica"))
					.build(),
				(ctx, request) -> run(() -> {
					String handle = store.create(caller(ctx));
					return json("basket_id", handle, "replica", replica);
				}));
		McpSyncTool add = McpSyncTool.of(
				Tool.builder("add_document", objectSchema("basket_id", "document"))
					.description("Add an allowlisted document key, never a client-provided path.")
					.outputSchema(json("type", "object", "properties",
							json("documents", json("type", "array", "items", STRING), "text", STRING, "replica",
									STRING),
							"required", List.of("documents", "text", "replica")))
					.build(),
				(ctx, request) -> run(() -> {
					String document = argument(request, "document");
					List<String> documents = store.add(argument(request, "basket_id"), caller(ctx), document);
					return json("documents", documents, "text", DOCUMENTS.get(document), "replica", replica);
				}));
		this.tools.put(create.definition().name(), create);
		this.tools.put(add.definition().name(), add);
	}

	@Override
	public ToolsPage list(McpRequestContext ctx, String cursor) {
		// Insertion order: the listing is identical on every request and replica.
		return ToolsPage.of(this.tools.values().stream().map(McpSyncTool::definition).toList());
	}

	@Override
	public McpSyncTool find(McpRequestContext ctx, String name) {
		return this.tools.get(name);
	}

	static String caller(McpRequestContext ctx) {
		return ctx.transportContext().get(CALLER_KEY) instanceof String owner ? owner : LOCAL_PROCESS;
	}

	private static String argument(CallToolRequest request, String name) {
		// The SDK has already validated the arguments against the input schema.
		Map<String, Object> arguments = request.arguments() == null ? Map.of() : request.arguments();
		return arguments.get(name) instanceof String value ? value : "";
	}

	private static McpSyncResponse<CallToolOutcome> run(Supplier<Map<String, Object>> action) {
		try {
			// With no content, the SDK adds the structured result as JSON text content.
			return McpSyncResponse.result(CallToolResult.builder().structuredContent(action.get()).build());
		}
		catch (ToolFailure failure) {
			return McpSyncResponse.result(CallToolResult.builder()
				.addContent(TextContent.builder(failure.getMessage()).build())
				.isError(true)
				.build());
		}
	}

	private static Map<String, Object> objectSchema(String first, String second) {
		return json("type", "object", "properties", json(first, STRING, second, STRING), "required",
				List.of(first, second));
	}

	/** An insertion-ordered JSON object, so listings are byte-identical across runs and replicas. */
	private static Map<String, Object> json(Object... pairs) {
		Map<String, Object> map = new LinkedHashMap<>();
		for (int i = 0; i < pairs.length; i += 2) {
			map.put((String) pairs[i], pairs[i + 1]);
		}
		return map;
	}

}
