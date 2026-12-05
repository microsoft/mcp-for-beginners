package com.microsoft.mcp.sample.migration;

import static com.microsoft.mcp.sample.migration.Run.LEGACY;
import static com.microsoft.mcp.sample.migration.Run.MODERN;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertInstanceOf;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Duration;
import java.util.List;
import java.util.Map;

import com.microsoft.mcp.sample.migration.NegotiationException.DowngradeRefused;
import com.microsoft.mcp.sample.migration.NegotiationException.ModernPeer;
import com.microsoft.mcp.sample.migration.NegotiationException.NoMutualVersion;
import com.microsoft.mcp.sample.migration.NegotiationException.PeerUnavailable;
import com.microsoft.mcp.sample.migration.NegotiationException.SilentDowngrade;
import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse.JSONRPCError;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * The stdio probe: {@code server/discover} first, then a fallback that the caller has to
 * allow. Mirrors {@code StdioCompatibilityTests} in the Python solution.
 */
@Timeout(60)
class StdioCompatibilityTest {

	private static final List<String> DISCOVER = List.of("server/discover");

	// With output-schema caching on, the legacy client lists tools inside initialize().
	private static final List<String> FALLBACK = List.of("server/discover", "initialize",
			"notifications/initialized", "tools/list");

	@Test
	void discoverSuccessRunsModern() {
		try (Run run = Run.stdio(Peers.stdio("auth_error_peer.py", Peers.TOKEN), Run.strict())) {
			run.assertNegotiated("modern", MODERN);
			assertEquals(DISCOVER, run.sent());

			Outcome forecast = Exercise.tryTool(run.connection(), "get_forecast", Run.SEATTLE);
			assertEquals("ok", forecast.status(), forecast.detail());
			assertEquals(Run.FORECAST, forecast.structured());
			assertEquals(List.of("server/discover", "tools/list", "tools/call"), run.sent());
			assertEquals(MODERN, RevisionProof.requireModern(run.records()).version());
		}
	}

	@Test
	void unsupportedVersionErrorRetriesWithoutFallback() {
		JSONRPCError unsupported = new JSONRPCError(-32022, "Unsupported protocol version",
				Map.of("supported", List.of(MODERN), "requested", MODERN));
		try (Run run = StubTransport.replying(unsupported, StubTransport.discovered(MODERN))
			.negotiate(Run.allowLegacy())) {
			run.assertNegotiated("modern", MODERN);
			assertEquals(List.of("server/discover", "server/discover"), run.sent());
			assertTrue(run.trace().events("fallback").isEmpty());
		}
	}

	@Test
	void noMutualVersionNeverFallsBack() {
		JSONRPCError unsupported = new JSONRPCError(-32022, "Unsupported protocol version",
				Map.of("supported", List.of("2099-01-01"), "requested", MODERN));
		try (Run run = StubTransport.replying(unsupported).negotiate(Run.allowLegacy())) {
			NoMutualVersion error = assertInstanceOf(NoMutualVersion.class, run.error());
			assertTrue(error.getMessage().contains("[2099-01-01]"), error.getMessage());
			assertEquals(DISCOVER, run.sent());
		}
	}

	@Test
	void otherModernErrorsNeverFallBack() {
		for (int code : new int[] { -32020, -32021 }) {
			JSONRPCError modern = new JSONRPCError(code, "Modern error");
			try (Run run = StubTransport.replying(modern).negotiate(Run.allowLegacy())) {
				ModernPeer error = assertInstanceOf(ModernPeer.class, run.error(), "code " + code);
				assertTrue(error.getMessage().contains(String.valueOf(code)), error.getMessage());
				assertEquals(DISCOVER, run.sent());
			}
		}
	}

	@Test
	void unrecognizedLegacyRepliesFallBackWhenAllowed() {
		Map<String, Integer> flavors = Map.of("method-not-found", -32601, "invalid-params", -32602,
				"implementation-defined", -32000, "empty-result", 0);
		flavors.forEach((flavor, code) -> {
			try (Run run = Run.stdio(Peers.stdio("legacy_peer.py", "--discover-error", flavor),
					Run.allowLegacy())) {
				run.assertNegotiated("legacy", LEGACY);
				assertEquals(FALLBACK, run.sent(), flavor);
				Map<String, Object> reply = run.trace().replyTo("server/discover");
				if (code == 0) {
					assertEquals(Map.of(), reply.get("result"), flavor);
				}
				else {
					assertEquals(code, WireTrace.asMap(reply.get("error")).get("code"), flavor);
				}
				assertEquals(true, run.trace().events("fallback").get(0).get("restarted"), flavor);

				// The downgrade was chosen, and the trace says so: the guard rejects it.
				SilentDowngrade guard = assertThrows(SilentDowngrade.class,
						() -> RevisionProof.requireModern(run.records()));
				assertTrue(guard.getMessage().contains("legacy"), guard.getMessage());
			}
		});
	}

	@Test
	void silentPeerTimesOutThenFallsBackWhenAllowed() {
		Negotiator.Options quick = Run.allowLegacy().withProbeTimeout(Run.SILENT);
		try (Run run = Run.stdio(Peers.stdio("legacy_peer.py", "--discover-error", "silent"), quick)) {
			run.assertNegotiated("legacy", LEGACY);
			assertEquals(FALLBACK, run.sent());
			assertEquals(1, run.trace().events("probe-timeout").size());
		}

		Negotiator.Options refused = Run.strict().withProbeTimeout(Run.SILENT);
		try (Run run = Run.stdio(Peers.stdio("legacy_peer.py", "--discover-error", "silent"), refused)) {
			DowngradeRefused error = assertInstanceOf(DowngradeRefused.class, run.error());
			assertTrue(error.getMessage().startsWith("no reply to server/discover within 1s"), error.getMessage());
			assertEquals(DISCOVER, run.sent());
		}
	}

	@Test
	void deadPeerFailsWithinTheBound() {
		Negotiator.Options quick = new Negotiator.Options(true, Run.SILENT, Run.SILENT);
		Duration bound = Run.SILENT.multipliedBy(2).plusSeconds(5);
		for (String mode : new String[] { "silent", "garbage" }) {
			try (Run run = Run.stdio(Peers.stdio("broken_peer.py", "--mode", mode), quick)) {
				assertInstanceOf(PeerUnavailable.class, run.error(), mode + ": " + run.error());
				assertTrue(run.took().compareTo(bound) < 0, mode + " took " + run.took());
				assertEquals("unproven", RevisionProof.prove(run.records()).era(), mode);
			}
		}
	}

}
