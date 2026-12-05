package com.microsoft.mcp.sample.migration;

import io.modelcontextprotocol.modern.McpSchema.DiscoverResult;
import io.modelcontextprotocol.spec.McpSchema.InitializeResult;

/**
 * A peer the client negotiated with. The Java SDK keeps the two eras in separate clients,
 * so a connection is either a {@link Modern} client from
 * {@code io.modelcontextprotocol.modern.client} or a {@link Legacy} client from
 * {@code io.modelcontextprotocol.client}. Close it to stop the peer.
 */
public sealed interface Connection extends AutoCloseable {

	Negotiated negotiated();

	@Override
	void close();

	/**
	 * How the client settled on a revision.
	 * @param era {@code modern} or {@code legacy}
	 * @param version the protocol version in use
	 * @param evidence why the client chose it
	 */
	record Negotiated(String era, String version, String evidence) {
	}

	/** A 2026-07-28 client that probed with {@code server/discover}. */
	record Modern(io.modelcontextprotocol.modern.client.McpSyncClient client, DiscoverResult discovered,
			Negotiated negotiated, Runnable closer) implements Connection {

		@Override
		public void close() {
			this.closer.run();
		}

	}

	/** A 2025-11-25 client the lab chose on purpose after the probe failed. */
	record Legacy(io.modelcontextprotocol.client.McpSyncClient client, InitializeResult initialized,
			Negotiated negotiated) implements Connection {

		@Override
		public void close() {
			this.client.closeGracefully();
		}

	}

}
