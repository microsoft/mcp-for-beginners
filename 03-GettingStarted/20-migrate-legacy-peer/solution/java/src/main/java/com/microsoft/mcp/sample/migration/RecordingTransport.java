package com.microsoft.mcp.sample.migration;

import java.util.Map;

import io.modelcontextprotocol.modern.JsonRpc.JSONRPCMessage;
import io.modelcontextprotocol.modern.client.McpTimeoutException;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpHttpStatusException;
import io.modelcontextprotocol.modern.client.transport.McpTransportRequest;
import reactor.core.publisher.Flux;

/**
 * Wraps a modern (2026-07-28) transport and records every request, every message the
 * peer sends back, and the HTTP statuses and timeouts that end an exchange. The trace is
 * the evidence: it shows which methods went out, so a test can prove that no
 * {@code initialize} was sent.
 */
public final class RecordingTransport implements McpClientTransport {

	private final McpClientTransport delegate;

	private final WireTrace trace;

	public RecordingTransport(McpClientTransport delegate, WireTrace trace) {
		this.delegate = delegate;
		this.trace = trace;
	}

	@Override
	public Flux<JSONRPCMessage> exchange(McpTransportRequest request) {
		return Flux.defer(() -> {
			this.trace.sent(request.message());
			return this.delegate.exchange(request)
				.doOnNext(this.trace::received)
				.doOnError(McpHttpStatusException.class,
						ex -> this.trace.event("http-status",
								Map.of("method", request.method(), "status", ex.statusCode())))
				.doOnError(McpTimeoutException.class, ex -> this.trace.event("timeout",
						Map.of("method", request.method(), "seconds", ex.timeout().toMillis() / 1000.0)));
		});
	}

	@Override
	public boolean mirrorsToolParams() {
		return this.delegate.mirrorsToolParams();
	}

}
