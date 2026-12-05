package com.microsoft.mcp.sample.migration;

import java.util.Map;

import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.json.TypeRef;
import io.modelcontextprotocol.json.schema.JsonSchemaValidator.ValidationResponse;
import io.modelcontextprotocol.modern.McpException;
import io.modelcontextprotocol.modern.McpSchema;
import io.modelcontextprotocol.spec.McpError;

/**
 * Tries a feature on a negotiated peer and reports an {@link Outcome}. A feature the
 * peer doesn't advertise is {@code unsupported} and is never sent. A feature the peer
 * advertises but gets wrong is {@code failed}.
 */
public final class Exercise {

	private static final TypeRef<Map<String, Object>> MAP = new TypeRef<>() {
	};

	private Exercise() {
	}

	/**
	 * Calls a tool and checks its structured result against the tool's output schema.
	 * <p>
	 * The legacy client checks the schema itself when schema caching is on. The modern
	 * client in SDK 2.2.0 returns {@code structuredContent} without checking it, so this
	 * helper checks it with the SDK's own {@code JsonSchemaValidator}.
	 */
	public static Outcome tryTool(Connection connection, String name, Map<String, Object> arguments) {
		return switch (connection) {
			case Connection.Modern modern -> tryModernTool(modern, name, arguments);
			case Connection.Legacy legacy -> tryLegacyTool(legacy, name, arguments);
		};
	}

	/** Lists resources, or reports {@code unsupported} without sending anything. */
	public static Outcome tryResources(Connection connection) {
		try {
			return switch (connection) {
				case Connection.Modern modern -> {
					McpSchema.ServerCapabilities capabilities = modern.discovered().capabilities();
					if (capabilities == null || capabilities.resources() == null) {
						yield Outcome.unsupported("the peer doesn't advertise the resources capability");
					}
					yield Outcome.ok(modern.client().resources().list().resources().size() + " resources", null);
				}
				case Connection.Legacy legacy -> {
					var capabilities = legacy.client().getServerCapabilities();
					if (capabilities == null || capabilities.resources() == null) {
						yield Outcome.unsupported("the peer doesn't advertise the resources capability");
					}
					yield Outcome.ok(legacy.client().listResources().resources().size() + " resources", null);
				}
			};
		}
		catch (McpException ex) {
			return jsonRpcFailure(ex.error().code(), ex.error().message());
		}
		catch (McpError ex) {
			return jsonRpcFailure(ex.getJsonRpcError().code(), ex.getJsonRpcError().message());
		}
	}

	private static Outcome tryModernTool(Connection.Modern modern, String name, Map<String, Object> arguments) {
		McpSchema.ServerCapabilities capabilities = modern.discovered().capabilities();
		if (capabilities == null || capabilities.tools() == null) {
			return Outcome.unsupported("the peer doesn't advertise the tools capability");
		}
		McpSchema.Tool tool = modern.client()
			.listTools()
			.list()
			.tools()
			.stream()
			.filter(listed -> name.equals(listed.name()))
			.findFirst()
			.orElse(null);
		if (tool == null) {
			return Outcome.unsupported("the peer doesn't list a tool named '" + name + "'");
		}
		McpSchema.CallToolResult result;
		try {
			result = modern.client().tool(tool).arguments(arguments).call();
		}
		catch (McpException ex) {
			return jsonRpcFailure(ex.error().code(), ex.error().message());
		}
		if (Boolean.TRUE.equals(result.isError())) {
			return Outcome.failed("the tool reported an error");
		}
		return checked(name, tool.outputSchema(), result.structuredContent());
	}

	private static Outcome tryLegacyTool(Connection.Legacy legacy, String name, Map<String, Object> arguments) {
		var capabilities = legacy.client().getServerCapabilities();
		if (capabilities == null || capabilities.tools() == null) {
			return Outcome.unsupported("the peer doesn't advertise the tools capability");
		}
		// initialize() already listed the tools to fill the output-schema cache; list
		// again so a tool added since then still counts.
		boolean listed = legacy.client().listTools().tools().stream().anyMatch(tool -> name.equals(tool.name()));
		if (!listed) {
			return Outcome.unsupported("the peer doesn't list a tool named '" + name + "'");
		}
		io.modelcontextprotocol.spec.McpSchema.CallToolResult result;
		try {
			result = legacy.client()
				.callTool(io.modelcontextprotocol.spec.McpSchema.CallToolRequest.builder(name)
					.arguments(arguments)
					.build());
		}
		catch (McpError ex) {
			return jsonRpcFailure(ex.getJsonRpcError().code(), ex.getJsonRpcError().message());
		}
		catch (IllegalArgumentException ex) {
			// The legacy client's own output-schema check.
			return Outcome.failed("Invalid structured content: " + ex.getMessage());
		}
		if (Boolean.TRUE.equals(result.isError())) {
			return Outcome.failed("the tool reported an error");
		}
		return Outcome.ok("structured content matched the output schema", asMap(result.structuredContent()));
	}

	private static Outcome checked(String name, Map<String, Object> schema, Object structured) {
		if (schema != null) {
			if (structured == null) {
				return Outcome.failed("Invalid structured content: tool '" + name
						+ "' declares an output schema but returned no structured content");
			}
			ValidationResponse validation = McpJsonDefaults.getSchemaValidator().validate(schema, structured);
			if (!validation.valid()) {
				return Outcome.failed("Invalid structured content: " + validation.errorMessage());
			}
		}
		return Outcome.ok("structured content matched the output schema", asMap(structured));
	}

	private static Outcome jsonRpcFailure(Integer code, String message) {
		return Outcome.failed("JSON-RPC error " + code + ": " + message);
	}

	private static Map<String, Object> asMap(Object structured) {
		return structured == null ? null : McpJsonDefaults.getMapper().convertValue(structured, MAP);
	}

}
