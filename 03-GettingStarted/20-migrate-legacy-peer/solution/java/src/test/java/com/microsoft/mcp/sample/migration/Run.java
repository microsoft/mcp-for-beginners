package com.microsoft.mcp.sample.migration;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;

import java.time.Duration;
import java.util.List;
import java.util.Map;

import com.microsoft.mcp.sample.migration.Negotiator.Options;
import io.modelcontextprotocol.client.transport.ServerParameters;

/**
 * One negotiation and its evidence: the trace, the connection or the error, and how long
 * it took. Close it to stop the peer.
 */
record Run(WireTrace trace, Connection connection, NegotiationException error, Duration took)
		implements AutoCloseable {

	/** How long to wait for a peer that never answers. */
	static final Duration SILENT = Duration.ofSeconds(1);

	/** How long to wait for a peer that does answer, including its start-up. */
	static final Duration ANSWER = Duration.ofSeconds(20);

	static final String MODERN = RevisionProof.MODERN;

	static final String LEGACY = "2025-11-25";

	static final Map<String, Object> FORECAST = Map.of("city", "Seattle", "temperature_c", 21.5, "conditions",
			"sunny");

	static final Map<String, Object> SEATTLE = Map.of("city", "Seattle");

	static Options strict() {
		return new Options(false, ANSWER, ANSWER);
	}

	static Options allowLegacy() {
		return strict().allowingLegacy();
	}

	static Run stdio(ServerParameters peer, Options options) {
		WireTrace trace = new WireTrace();
		long start = System.nanoTime();
		try {
			return new Run(trace, Negotiator.stdio(peer, trace, options), null, since(start));
		}
		catch (NegotiationException ex) {
			return new Run(trace, null, ex, since(start));
		}
	}

	static Run http(String url, Options options) {
		WireTrace trace = new WireTrace();
		long start = System.nanoTime();
		try {
			return new Run(trace, Negotiator.http(url, trace, options), null, since(start));
		}
		catch (NegotiationException ex) {
			return new Run(trace, null, ex, since(start));
		}
	}

	List<String> sent() {
		return this.trace.sent();
	}

	List<Map<String, Object>> records() {
		return this.trace.records();
	}

	void assertNegotiated(String era, String version) {
		assertNotNull(this.connection, () -> "negotiation failed: " + this.error);
		assertEquals(new Connection.Negotiated(era, version, this.connection.negotiated().evidence()),
				this.connection.negotiated());
		RevisionProof.Proof proof = RevisionProof.prove(records());
		assertEquals(era, proof.era(), proof.detail());
		assertEquals(version, proof.version(), proof.detail());
	}

	@Override
	public void close() {
		if (this.connection != null) {
			this.connection.close();
		}
	}

	private static Duration since(long start) {
		return Duration.ofNanos(System.nanoTime() - start);
	}

}
