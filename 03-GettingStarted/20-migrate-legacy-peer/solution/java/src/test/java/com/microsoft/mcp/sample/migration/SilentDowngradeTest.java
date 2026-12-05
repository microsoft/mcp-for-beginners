package com.microsoft.mcp.sample.migration;

import static com.microsoft.mcp.sample.migration.Run.LEGACY;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertInstanceOf;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Duration;
import java.util.List;
import java.util.Map;

import com.microsoft.mcp.sample.migration.NegotiationException.DowngradeRefused;
import com.microsoft.mcp.sample.migration.NegotiationException.SilentDowngrade;
import io.modelcontextprotocol.client.transport.StdioClientTransport;
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.McpSyncClient;
import io.modelcontextprotocol.modern.client.transport.StdioMcpClientTransport;
import io.modelcontextprotocol.spec.McpSchema.InitializeResult;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * A client that requires 2026-07-28 must fail loudly on an old peer, and the trace
 * guard must catch a downgrade that the client didn't report. Mirrors
 * {@code SilentDowngradeTests} in the Python solution.
 */
@Timeout(60)
class SilentDowngradeTest {

	@Test
	void clientRequiringModernFailsLoudlyOnOldPeer() {
		Map<String, String> flavors = Map.of("method-not-found", "-32601 (Method not found)",
				"implementation-defined", "-32000 (Server not initialized)");
		flavors.forEach((flavor, evidence) -> {
			try (Run run = Run.stdio(Peers.stdio("legacy_peer.py", "--discover-error", flavor), Run.strict())) {
				DowngradeRefused error = assertInstanceOf(DowngradeRefused.class, run.error(), flavor);
				assertEquals("server/discover failed with " + evidence + ". The peer may be a 2025-11-25 server, "
						+ "but this client requires 2026-07-28 and won't fall back to initialize.", error.getMessage());
				assertEquals(List.of("server/discover"), run.sent(), flavor);
				assertFalse(run.sent().contains("initialize"), flavor);
				assertEquals(1, run.trace().events("refused-fallback").size(), flavor);
				assertEquals("unproven", RevisionProof.prove(run.records()).era(), flavor);
			}
		});
	}

	/**
	 * Without the probe, the modern client sends the call straight away, and an old peer
	 * that skips its own handshake check answers it under 2025 rules. Only the trace
	 * guard notices.
	 */
	@Test
	void sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt() {
		WireTrace trace = new WireTrace();
		StdioMcpClientTransport transport = StdioMcpClientTransport
			.builder(Peers.stdio("legacy_peer.py"))
			.shutdownTimeout(Duration.ofSeconds(2))
			.start();
		try {
			McpSyncClient client = McpClient.sync(new RecordingTransport(transport, trace))
				.roundTimeout(Run.ANSWER)
				.build();
			McpSchema.CallToolResult result = client.tool("get_forecast").arguments(Run.SEATTLE).call();

			// SDK 2.2.0 accepts the 2025 answer: it has no resultType, and the client
			// reads a missing resultType as "complete".
			assertEquals(Run.FORECAST, result.structuredContent());
			assertEquals(List.of("tools/call"), trace.sent());
			assertEquals(null, WireTrace.asMap(trace.replyTo("tools/call").get("result")).get("resultType"));

			SilentDowngrade guard = assertThrows(SilentDowngrade.class,
					() -> RevisionProof.requireModern(trace.records()));
			assertEquals("expected 2026-07-28 on the wire, but the trace shows unproven: "
					+ "requests were answered, but no handshake or discovery succeeded", guard.getMessage());
		}
		finally {
			transport.close();
		}
	}

	@Test
	void legacyClientIsADeliberateChoice() {
		// The SDK keeps the 2025 client in a different package. Picking it is the
		// downgrade; nothing in the modern client switches to it.
		WireTrace trace = new WireTrace();
		var transport = new RecordingLegacyTransport(
				new StdioClientTransport(Peers.stdio("legacy_peer.py"), McpJsonDefaults.getMapper()), trace);
		var client = io.modelcontextprotocol.client.McpClient.sync(transport)
			.requestTimeout(Run.ANSWER)
			.initializationTimeout(Run.ANSWER)
			.build();
		try {
			InitializeResult initialized = client.initialize();
			assertEquals(LEGACY, initialized.protocolVersion());
			assertEquals(List.of("initialize", "notifications/initialized"), trace.sent());

			RevisionProof.Proof proof = RevisionProof.prove(trace.records());
			assertEquals(new RevisionProof.Proof("legacy", LEGACY, proof.detail()), proof);
			SilentDowngrade guard = assertThrows(SilentDowngrade.class,
					() -> RevisionProof.requireModern(trace.records()));
			assertTrue(guard.getMessage().startsWith("expected 2026-07-28 on the wire, but the trace shows legacy"),
					guard.getMessage());
		}
		finally {
			client.closeGracefully();
		}
	}

	@Test
	void traceGuardRejectsMixedEras() {
		WireTrace trace = new WireTrace();
		trace.sent(Map.of("jsonrpc", "2.0", "id", 1, "method", "server/discover"));
		trace.received(Map.of("jsonrpc", "2.0", "id", 1, "result", StubTransport.discovered(Run.MODERN)));
		trace.sent(Map.of("jsonrpc", "2.0", "id", 2, "method", "initialize"));
		trace.received(Map.of("jsonrpc", "2.0", "id", 2, "result", Map.of("protocolVersion", LEGACY)));

		assertEquals("conflict", RevisionProof.prove(trace.records()).era());
		assertThrows(SilentDowngrade.class, () -> RevisionProof.requireModern(trace.records()));
	}

}
