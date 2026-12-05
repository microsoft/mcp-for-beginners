package com.microsoft.mcp.sample.migration;

import static org.junit.jupiter.api.Assertions.fail;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;
import java.util.Map;

import io.modelcontextprotocol.modern.JsonRpc.JSONRPCMessage;
import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse;
import io.modelcontextprotocol.modern.JsonRpc.JSONRPCResponse.JSONRPCError;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpTransportRequest;
import reactor.core.publisher.Flux;

/**
 * A modern transport that answers each request with the next scripted reply. It reaches
 * replies the sample peers never send, such as a {@code -32022} with a mutual version.
 */
final class StubTransport implements McpClientTransport {

	private final Deque<Object> replies;

	private StubTransport(List<Object> replies) {
		this.replies = new ArrayDeque<>(replies);
	}

	/** Each reply is a result map or a {@link JSONRPCError}. */
	static StubTransport replying(Object... replies) {
		return new StubTransport(List.of(replies));
	}

	static Map<String, Object> discovered(String... versions) {
		return Map.of("supportedVersions", List.of(versions), "capabilities", Map.of("tools", Map.of()),
				"resultType", "complete", "ttlMs", 0, "cacheScope", "private");
	}

	@Override
	public Flux<JSONRPCMessage> exchange(McpTransportRequest request) {
		Object reply = this.replies.poll();
		if (reply == null) {
			return fail("The stub has no reply left for " + request.method());
		}
		Object id = request.message().id();
		return Flux.just(reply instanceof JSONRPCError error ? JSONRPCResponse.error(id, error)
				: JSONRPCResponse.result(id, reply));
	}

	/** Negotiates over this stub. A fallback is a test failure: a stub has no legacy peer. */
	Run negotiate(Negotiator.Options options) {
		WireTrace trace = new WireTrace();
		try {
			return new Run(trace, Negotiator.negotiate(this, () -> {
			}, "stdio", () -> fail("The negotiator fell back to initialize."), trace, options), null, null);
		}
		catch (NegotiationException ex) {
			return new Run(trace, null, ex, null);
		}
	}

}
