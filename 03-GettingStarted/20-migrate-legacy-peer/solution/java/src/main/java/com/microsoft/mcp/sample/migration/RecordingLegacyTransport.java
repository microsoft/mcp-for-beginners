package com.microsoft.mcp.sample.migration;

import java.util.List;
import java.util.function.Consumer;
import java.util.function.Function;

import io.modelcontextprotocol.json.TypeRef;
import io.modelcontextprotocol.spec.McpClientTransport;
import io.modelcontextprotocol.spec.McpSchema.JSONRPCMessage;
import reactor.core.publisher.Mono;

/**
 * Wraps a legacy (2025-11-25) transport from the {@code io.modelcontextprotocol.client}
 * package and records into the same {@link WireTrace} as {@link RecordingTransport}, so
 * one trace shows the modern probe and any deliberate fallback that followed it.
 */
public final class RecordingLegacyTransport implements McpClientTransport {

	private final McpClientTransport delegate;

	private final WireTrace trace;

	public RecordingLegacyTransport(McpClientTransport delegate, WireTrace trace) {
		this.delegate = delegate;
		this.trace = trace;
	}

	@Override
	public Mono<Void> connect(Function<Mono<JSONRPCMessage>, Mono<JSONRPCMessage>> handler) {
		return this.delegate.connect(incoming -> handler.apply(incoming.doOnNext(this.trace::received)));
	}

	@Override
	public Mono<Void> sendMessage(JSONRPCMessage message) {
		return Mono.defer(() -> {
			this.trace.sent(message);
			return this.delegate.sendMessage(message);
		});
	}

	@Override
	public void setExceptionHandler(Consumer<Throwable> handler) {
		this.delegate.setExceptionHandler(handler);
	}

	@Override
	public Mono<Void> closeGracefully() {
		return this.delegate.closeGracefully();
	}

	@Override
	public void close() {
		this.delegate.close();
	}

	@Override
	public <T> T unmarshalFrom(Object data, TypeRef<T> typeRef) {
		return this.delegate.unmarshalFrom(data, typeRef);
	}

	@Override
	public List<String> protocolVersions() {
		return this.delegate.protocolVersions();
	}

}
