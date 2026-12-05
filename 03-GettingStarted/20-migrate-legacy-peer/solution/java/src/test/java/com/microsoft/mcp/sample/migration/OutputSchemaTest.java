package com.microsoft.mcp.sample.migration;

import static com.microsoft.mcp.sample.migration.Run.LEGACY;
import static com.microsoft.mcp.sample.migration.Run.MODERN;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Map;

import io.modelcontextprotocol.modern.McpSchema;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * Servers MUST return structured results that conform to the tool's output schema, and
 * clients SHOULD validate them. Mirrors {@code OutputSchemaTests} in the Python solution.
 */
@Timeout(60)
class OutputSchemaTest {

	@Test
	void structuredContentMatchesTheOutputSchema() {
		try (Run modern = Run.stdio(Peers.stdio("auth_error_peer.py", Peers.TOKEN), Run.strict())) {
			modern.assertNegotiated("modern", MODERN);
			Outcome forecast = Exercise.tryTool(modern.connection(), "get_forecast", Run.SEATTLE);
			assertEquals(Outcome.ok("structured content matched the output schema", Run.FORECAST), forecast);
		}
		try (Run legacy = Run.stdio(Peers.stdio("legacy_peer.py"), Run.allowLegacy())) {
			legacy.assertNegotiated("legacy", LEGACY);
			Outcome forecast = Exercise.tryTool(legacy.connection(), "get_forecast", Run.SEATTLE);
			assertEquals(Outcome.ok("structured content matched the output schema", Run.FORECAST), forecast);
		}
	}

	@Test
	void structuredContentThatBreaksTheSchemaIsRejected() {
		Map<String, Object> broken = Map.of("city", "Seattle", "temperature_c", "warm");
		try (Run modern = Run.stdio(Peers.stdio("auth_error_peer.py", Peers.TOKEN, "--bad-output"), Run.strict())) {
			modern.assertNegotiated("modern", MODERN);
			Connection.Modern connection = (Connection.Modern) modern.connection();

			// The modern client in SDK 2.2.0 hands the content back without checking it...
			McpSchema.CallToolResult raw = connection.client().tool("get_forecast").arguments(Run.SEATTLE).call();
			assertEquals(broken, raw.structuredContent());

			// ...so the helper checks it with the SDK's JsonSchemaValidator.
			Outcome forecast = Exercise.tryTool(connection, "get_forecast", Run.SEATTLE);
			assertEquals("failed", forecast.status());
			assertTrue(forecast.detail().startsWith("Invalid structured content: "), forecast.detail());
		}
		try (Run legacy = Run.stdio(Peers.stdio("legacy_peer.py", "--bad-output"), Run.allowLegacy())) {
			legacy.assertNegotiated("legacy", LEGACY);

			// The legacy client checks the schema itself once it has listed the tools.
			Outcome forecast = Exercise.tryTool(legacy.connection(), "get_forecast", Run.SEATTLE);
			assertEquals("failed", forecast.status());
			assertTrue(forecast.detail().startsWith("Invalid structured content: Tool call result validation failed"),
					forecast.detail());
			Map<String, Object> reply = legacy.trace().replyTo("tools/call");
			assertEquals(broken, WireTrace.asMap(WireTrace.asMap(reply.get("result")).get("structuredContent")));
		}
	}

}
