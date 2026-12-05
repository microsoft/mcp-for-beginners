package com.microsoft.mcp.sample.migration;

import java.time.Duration;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.concurrent.TimeoutException;
import java.util.function.Supplier;

import com.microsoft.mcp.sample.migration.Connection.Negotiated;
import com.microsoft.mcp.sample.migration.NegotiationException.DowngradeRefused;
import com.microsoft.mcp.sample.migration.NegotiationException.ModernPeer;
import com.microsoft.mcp.sample.migration.NegotiationException.NoMutualVersion;
import com.microsoft.mcp.sample.migration.NegotiationException.PeerUnavailable;
import com.microsoft.mcp.sample.migration.NegotiationException.PermissionDenied;
import io.modelcontextprotocol.client.transport.HttpClientStreamableHttpTransport;
import io.modelcontextprotocol.client.transport.ServerParameters;
import io.modelcontextprotocol.client.transport.StdioClientTransport;
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpException;
import io.modelcontextprotocol.modern.McpSchema;
import io.modelcontextprotocol.modern.McpSchema.DiscoverResult;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.McpInvalidResultException;
import io.modelcontextprotocol.modern.client.McpResponseLostException;
import io.modelcontextprotocol.modern.client.McpSyncClient;
import io.modelcontextprotocol.modern.client.McpTimeoutException;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpHttpStatusException;
import io.modelcontextprotocol.modern.client.transport.StdioMcpClientTransport;
import io.modelcontextprotocol.spec.McpError;
import io.modelcontextprotocol.spec.McpSchema.InitializeResult;

/**
 * The lab's connection policy, built on the official Java SDK 2.2.0.
 * <p>
 * The SDK's modern client ({@code io.modelcontextprotocol.modern.client}) speaks only
 * 2026-07-28 and never sends {@code initialize}. Its legacy client
 * ({@code io.modelcontextprotocol.client}) speaks the 2025 revisions and always starts
 * with {@code initialize}. Neither one switches to the other on its own, so this class
 * makes that choice in the open:
 * <ol>
 * <li>Probe with {@code server/discover} through the modern client.</li>
 * <li>Use 2026-07-28 when the peer returns a DiscoverResult that lists it.</li>
 * <li>Refuse on a permission or auth error, or a recognized modern error. Neither is
 * evidence of an old peer.</li>
 * <li>Treat any other error, a reply that isn't a DiscoverResult, or (on stdio only)
 * silence as a sign of a legacy peer. Fall back to the legacy client only when
 * {@link Options#allowLegacy()} is true; otherwise throw {@link DowngradeRefused}.</li>
 * </ol>
 * On stdio, the fallback starts a new peer process for the legacy client, because the
 * two SDK clients don't share a transport.
 */
public final class Negotiator {

	/** The 2026-07-28 error code a peer uses to refuse a call on permissions. */
	public static final int PERMISSION_DENIED = -32010;

	private static final int UNSUPPORTED_PROTOCOL_VERSION = -32022;

	private static final List<Integer> OTHER_MODERN_ERRORS = List.of(-32020, -32021);

	private static final List<String> HANDSHAKE_VERSIONS = List.of("2024-11-05", "2025-03-26", "2025-06-18",
			"2025-11-25");

	private static final List<Integer> AUTH_STATUSES = List.of(401, 403);

	private Negotiator() {
	}

	/**
	 * How the client negotiates.
	 * @param allowLegacy whether the client may fall back to the 2025-11-25 handshake
	 * @param probeTimeout how long to wait for any modern reply, including
	 * {@code server/discover}
	 * @param handshakeTimeout how long to wait for {@code initialize} after a fallback
	 */
	public record Options(boolean allowLegacy, Duration probeTimeout, Duration handshakeTimeout) {

		/** Modern only, 10-second timeouts. */
		public static Options strict() {
			return new Options(false, Duration.ofSeconds(10), Duration.ofSeconds(10));
		}

		public Options allowingLegacy() {
			return new Options(true, this.probeTimeout, this.handshakeTimeout);
		}

		public Options withProbeTimeout(Duration timeout) {
			return new Options(this.allowLegacy, timeout, this.handshakeTimeout);
		}

		public Options withHandshakeTimeout(Duration timeout) {
			return new Options(this.allowLegacy, this.probeTimeout, timeout);
		}

	}

	/** The client name and version both SDK clients send. */
	public static final String CLIENT_NAME = "migration-lab-java";

	public static final String CLIENT_VERSION = "1.0.0";

	/** Starts the peer as a child process and negotiates over stdio. */
	public static Connection stdio(ServerParameters peer, WireTrace trace, Options options) {
		StdioMcpClientTransport transport = StdioMcpClientTransport.builder(peer)
			.shutdownTimeout(Duration.ofSeconds(2))
			.start();
		Supplier<io.modelcontextprotocol.spec.McpClientTransport> legacy = () -> new StdioClientTransport(peer,
				McpJsonDefaults.getMapper());
		return negotiate(transport, transport::close, "stdio", legacy, trace, options);
	}

	/** Negotiates with a Streamable HTTP endpoint such as {@code http://127.0.0.1:8000/mcp}. */
	public static Connection http(String url, WireTrace trace, Options options) {
		HttpClientMcpTransport transport = HttpClientMcpTransport.builder(url)
			.connectTimeout(options.probeTimeout())
			.build();
		java.net.URI uri = java.net.URI.create(url);
		String base = uri.getScheme() + "://" + uri.getRawAuthority();
		Supplier<io.modelcontextprotocol.spec.McpClientTransport> legacy = () -> HttpClientStreamableHttpTransport
			.builder(base)
			.endpoint(uri.getRawPath())
			.connectTimeout(options.handshakeTimeout())
			.build();
		return negotiate(transport, () -> {
		}, "http", legacy, trace, options);
	}

	/**
	 * Negotiates over any modern transport. Tests use it with stub transports to reach
	 * replies the sample peers never send.
	 * @param closer stops the modern transport
	 * @param kind {@code stdio} or {@code http}; on HTTP, silence is an outage
	 * @param legacy creates the transport for a deliberate fallback
	 */
	public static Connection negotiate(McpClientTransport transport, Runnable closer, String kind,
			Supplier<io.modelcontextprotocol.spec.McpClientTransport> legacy, WireTrace trace, Options options) {
		try {
			return probe(transport, closer, kind, legacy, trace, options);
		}
		catch (RuntimeException ex) {
			closer.run();
			throw ex;
		}
	}

	private static Connection probe(McpClientTransport transport, Runnable closer, String kind,
			Supplier<io.modelcontextprotocol.spec.McpClientTransport> legacy, WireTrace trace, Options options) {
		McpSyncClient client = McpClient.sync(new RecordingTransport(transport, trace))
			.clientInfo(McpSchema.Implementation.builder(CLIENT_NAME, CLIENT_VERSION).build())
			.roundTimeout(options.probeTimeout())
			.build();
		trace.event("probe", Map.of("version", RevisionProof.MODERN));
		DiscoverResult discovered;
		try {
			discovered = client.discover();
		}
		catch (McpTimeoutException ex) {
			String reason = "no reply to server/discover within " + seconds(options.probeTimeout()) + "s";
			if ("http".equals(kind)) {
				throw new PeerUnavailable(reason + "; on HTTP, silence is an outage, not era evidence", ex);
			}
			trace.event("probe-timeout", Map.of("seconds", options.probeTimeout().toMillis() / 1000.0));
			return fallBack(reason, closer, kind, legacy, trace, options);
		}
		catch (McpResponseLostException ex) {
			throw new PeerUnavailable("the peer closed before answering: " + ex.getMessage(), ex);
		}
		catch (McpHttpStatusException ex) {
			int status = ex.statusCode();
			if (AUTH_STATUSES.contains(status)) {
				throw new PermissionDenied(
						"server/discover was refused with HTTP " + status + "; auth never selects an era", ex);
			}
			if (status >= 500 || status == 405 || (status >= 300 && status < 400)) {
				throw new PeerUnavailable("server/discover failed with HTTP " + status + ", which isn't era evidence",
						ex);
			}
			String body = ex.body() == null || ex.body().isBlank() ? "an empty body" : "a body that isn't JSON-RPC";
			return fallBack("server/discover failed with HTTP " + status + " and " + body, closer, kind, legacy, trace,
					options);
		}
		catch (McpInvalidResultException ex) {
			return fallBack("server/discover returned a result that isn't a DiscoverResult", closer, kind, legacy,
					trace, options);
		}
		catch (McpException ex) {
			int code = ex.error().code();
			if (code == PERMISSION_DENIED) {
				throw new PermissionDenied(
						"server/discover was refused with " + code + ": " + ex.error().message(), ex);
			}
			if (code == UNSUPPORTED_PROTOCOL_VERSION) {
				throw new NoMutualVersion("the peer supports " + supported(ex) + "; this client speaks ["
						+ RevisionProof.MODERN + "]. It's a modern peer, so there's no fallback to initialize.", ex);
			}
			if (OTHER_MODERN_ERRORS.contains(code)) {
				throw new ModernPeer(
						"the peer is modern and refused the probe: " + code + " " + ex.error().message(), ex);
			}
			return fallBack("server/discover failed with " + code + " (" + ex.error().message() + ")", closer, kind,
					legacy, trace, options);
		}
		catch (RuntimeException ex) {
			throw new PeerUnavailable("server/discover failed before the peer answered: " + ex.getMessage(), ex);
		}

		// The SDK decodes leniently, so check the raw reply too: a DiscoverResult must
		// list its supported versions.
		Map<String, Object> reply = trace.replyTo(McpSchema.METHOD_SERVER_DISCOVER);
		Map<String, Object> raw = reply == null ? Map.of() : WireTrace.asMap(reply.get("result"));
		if (!(raw.get("supportedVersions") instanceof List<?>) || discovered.supportedVersions() == null) {
			return fallBack("server/discover returned a result that isn't a DiscoverResult", closer, kind, legacy,
					trace, options);
		}
		List<String> versions = discovered.supportedVersions();
		if (!versions.contains(RevisionProof.MODERN)) {
			if (versions.stream().anyMatch(HANDSHAKE_VERSIONS::contains)) {
				return fallBack("server/discover advertised only handshake versions " + versions, closer, kind,
						legacy, trace, options);
			}
			throw new NoMutualVersion("the peer supports " + versions + "; no mutual modern version", null);
		}
		Negotiated negotiated = new Negotiated("modern", RevisionProof.MODERN,
				"server/discover returned a DiscoverResult");
		trace.event("negotiated", Map.of("era", negotiated.era(), "version", negotiated.version()));
		return new Connection.Modern(client, discovered, negotiated, closer);
	}

	private static Connection fallBack(String reason, Runnable closer, String kind,
			Supplier<io.modelcontextprotocol.spec.McpClientTransport> legacy, WireTrace trace, Options options) {
		if (!options.allowLegacy()) {
			trace.event("refused-fallback", Map.of("reason", reason));
			throw new DowngradeRefused(reason + ". The peer may be a 2025-11-25 server, but this client requires "
					+ RevisionProof.MODERN + " and won't fall back to initialize.", null);
		}
		Map<String, Object> detail = new LinkedHashMap<>();
		detail.put("reason", reason);
		detail.put("restarted", "stdio".equals(kind));
		trace.event("fallback", detail);
		closer.run();

		var client = io.modelcontextprotocol.client.McpClient
			.sync(new RecordingLegacyTransport(legacy.get(), trace))
			.clientInfo(io.modelcontextprotocol.spec.McpSchema.Implementation.builder(CLIENT_NAME, CLIENT_VERSION)
				.build())
			.requestTimeout(options.handshakeTimeout())
			.initializationTimeout(options.handshakeTimeout())
			.enableCallToolSchemaCaching(true)
			.build();
		InitializeResult result;
		try {
			result = client.initialize();
		}
		catch (RuntimeException ex) {
			client.close();
			throw initializeFailed(reason, ex, options);
		}
		Negotiated negotiated = new Negotiated("legacy", result.protocolVersion(), reason);
		trace.event("negotiated", Map.of("era", negotiated.era(), "version", negotiated.version()));
		return new Connection.Legacy(client, result, negotiated);
	}

	private static NegotiationException initializeFailed(String reason, RuntimeException ex, Options options) {
		for (Throwable cause = ex; cause != null; cause = cause.getCause()) {
			if (cause instanceof TimeoutException) {
				return new PeerUnavailable(reason + ", and initialize got no reply within "
						+ seconds(options.handshakeTimeout()) + "s", ex);
			}
			if (cause instanceof McpError error && error.getJsonRpcError() != null) {
				var rpc = error.getJsonRpcError();
				if (Objects.equals(rpc.code(), UNSUPPORTED_PROTOCOL_VERSION)) {
					return new ModernPeer(reason + ", but initialize was refused with -32022, so the peer is modern. "
							+ "If it was still starting, raise the probe timeout.", ex);
				}
				if (Objects.equals(rpc.code(), PERMISSION_DENIED)) {
					return new PermissionDenied("initialize was refused with " + rpc.code() + ": " + rpc.message(), ex);
				}
				return new PeerUnavailable(
						reason + ", and initialize failed with " + rpc.code() + " (" + rpc.message() + ")", ex);
			}
		}
		return new PeerUnavailable(reason + ", and initialize failed: " + McpError.aggregateExceptionMessages(ex), ex);
	}

	private static List<String> supported(McpException ex) {
		List<String> versions = new ArrayList<>();
		if (WireTrace.asMap(ex.error().data()).get("supported") instanceof List<?> list) {
			list.forEach(version -> versions.add(String.valueOf(version)));
		}
		return versions;
	}

	private static String seconds(Duration duration) {
		double value = duration.toMillis() / 1000.0;
		return value == Math.rint(value) ? String.valueOf((long) value) : String.valueOf(value);
	}

}
