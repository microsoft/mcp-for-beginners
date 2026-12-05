package com.microsoft.mcp.sample.migration;

import static com.microsoft.mcp.sample.migration.Run.LEGACY;
import static com.microsoft.mcp.sample.migration.Run.MODERN;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertInstanceOf;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import java.util.Map;

import com.microsoft.mcp.sample.migration.NegotiationException.DowngradeRefused;
import com.microsoft.mcp.sample.migration.NegotiationException.PermissionDenied;
import io.modelcontextprotocol.modern.client.transport.McpHttpStatusException;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * Auth and permission errors are never era evidence, so they never trigger a downgrade.
 * Mirrors {@code PermissionTests} in the Python solution.
 */
@Timeout(60)
class PermissionTest {

	@Test
	void permissionErrorOnTheProbeNeverFallsBack() {
		try (Run run = Run.stdio(Peers.stdio("auth_error_peer.py", "--guard-discover"), Run.allowLegacy())) {
			PermissionDenied error = assertInstanceOf(PermissionDenied.class, run.error());
			assertEquals("server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN",
					error.getMessage());
			assertEquals(List.of("server/discover"), run.sent());
		}
	}

	@Test
	void permissionErrorOnACallFailsWithoutDowngrading() {
		try (Run run = Run.stdio(Peers.stdio("auth_error_peer.py"), Run.allowLegacy())) {
			run.assertNegotiated("modern", MODERN);
			Outcome forecast = Exercise.tryTool(run.connection(), "get_forecast", Run.SEATTLE);
			assertEquals(Outcome.failed("JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN"), forecast);
			assertEquals(List.of("server/discover", "tools/list", "tools/call"), run.sent());
			assertEquals(MODERN, RevisionProof.requireModern(run.records()).version());
		}
	}

	@Test
	void http401And403NeverTriggerDowngrade() throws Exception {
		Map<Integer, String> challenges = Map.of(401, "resource_metadata=", 403, "insufficient_scope");
		for (var entry : challenges.entrySet()) {
			int status = entry.getKey();
			try (Peers.HttpPeer peer = new Peers.HttpPeer(status); Run run = Run.http(peer.url, Run.allowLegacy())) {
				PermissionDenied error = assertInstanceOf(PermissionDenied.class, run.error(), "HTTP " + status);
				assertEquals("server/discover was refused with HTTP " + status + "; auth never selects an era",
						error.getMessage());
				assertEquals(List.of("server/discover"), run.sent(), "HTTP " + status);
				assertEquals(List.of(Map.of("method", "server/discover", "status", status)),
						run.trace().events("http-status"));

				// The SDK keeps the challenge, so the app can start the auth flow.
				McpHttpStatusException http = assertInstanceOf(McpHttpStatusException.class, error.getCause());
				String challenge = http.headers().firstValue("WWW-Authenticate").orElse("");
				assertTrue(challenge.startsWith("Bearer ") && challenge.contains(entry.getValue()), challenge);
			}
		}
	}

	@Test
	void httpEmpty400FallsBackOnlyWhenAllowed() throws Exception {
		try (Peers.HttpPeer peer = new Peers.HttpPeer(400); Run run = Run.http(peer.url, Run.strict())) {
			DowngradeRefused error = assertInstanceOf(DowngradeRefused.class, run.error());
			assertTrue(error.getMessage().startsWith("server/discover failed with HTTP 400 and an empty body"),
					error.getMessage());
			assertEquals(List.of("server/discover"), run.sent());
		}

		try (Peers.HttpPeer peer = new Peers.HttpPeer(400); Run run = Run.http(peer.url, Run.allowLegacy())) {
			run.assertNegotiated("legacy", LEGACY);
			assertEquals(List.of("server/discover", "initialize", "notifications/initialized", "tools/list"),
					run.sent());
			assertEquals(false, run.trace().events("fallback").get(0).get("restarted"));

			// This peer answers 2025 calls with no credentials at all. The fallback is
			// what lets that through, which is why the client has to opt in.
			Outcome forecast = Exercise.tryTool(run.connection(), "get_forecast", Run.SEATTLE);
			assertEquals("ok", forecast.status(), forecast.detail());
			assertEquals(Run.FORECAST, forecast.structured());
		}
	}

}
