package com.microsoft.mcp.sample.stateless;

import java.io.IOException;
import java.net.URI;
import java.net.URISyntaxException;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

import io.modelcontextprotocol.common.McpTransportContext;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.ServerHttpHeaderValidator;
import jakarta.servlet.Filter;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.ServletRequest;
import jakarta.servlet.ServletResponse;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

/**
 * Allows loopback origins and assigns fixed local teaching identities. Used by every
 * replica (as a servlet filter) and by the gateway.
 */
final class LocalBoundary implements Filter {

	/** Public teaching credentials, valid only on these loopback listeners. */
	private static final Map<String, String> TOKENS = Map.of("Bearer local-alice", "alice", "Bearer local-bob",
			"bob");

	private static final Set<String> LOCAL_HOSTS = Set.of("127.0.0.1", "localhost");

	/** The SDK's Host and Origin allowlists; {@link #check} validates them as well. */
	static final ServerHttpHeaderValidator HOST_VALIDATOR = DefaultServerTransportSecurityValidator.builder()
		.allowedHost("127.0.0.1:*")
		.allowedHost("localhost:*")
		.allowedOrigin("http://127.0.0.1")
		.allowedOrigin("http://127.0.0.1:*")
		.allowedOrigin("http://localhost")
		.allowedOrigin("http://localhost:*")
		.build();

	/** An allowed caller, or the HTTP rejection to send. */
	record Decision(String owner, int status, String message) {

		boolean allowed() {
			return this.owner != null;
		}

	}

	/**
	 * @param hostname the host name from the {@code Host} header, without the port
	 * @param origin the request's {@code Origin} header, or {@code null}
	 * @param authorization the {@code Authorization} header, or {@code null}
	 */
	static Decision check(String hostname, String origin, String authorization) {
		if (hostname == null || !LOCAL_HOSTS.contains(hostname.toLowerCase(Locale.ROOT))
				|| (origin != null && !isLocalOrigin(origin))) {
			return new Decision(null, 403, "Use a loopback host and origin");
		}
		String owner = TOKENS.get(authorization == null ? "" : authorization);
		if (owner == null) {
			return new Decision(null, 401, "Use a documented local teaching credential");
		}
		return new Decision(owner, 200, null);
	}

	private static boolean isLocalOrigin(String value) {
		try {
			URI uri = new URI(value);
			return "http".equals(uri.getScheme())
					&& uri.getUserInfo() == null
					&& LOCAL_HOSTS.contains(uri.getHost() == null ? "" : uri.getHost().toLowerCase(Locale.ROOT))
					&& (uri.getRawPath() == null || uri.getRawPath().isEmpty())
					&& uri.getRawQuery() == null && uri.getRawFragment() == null
					&& uri.getPort() <= 65535;
		}
		catch (URISyntaxException ex) {
			return false;
		}
	}

	/** The host name of a {@code Host} header value, or {@code null} if it has none. */
	static String hostname(String hostHeader) {
		if (hostHeader == null || hostHeader.isBlank()) {
			return null;
		}
		try {
			URI uri = new URI("http", hostHeader, null, null, null);
			return uri.getUserInfo() == null ? uri.getHost() : null;
		}
		catch (URISyntaxException ex) {
			return null;
		}
	}

	/** Moves the caller the filter authenticated into the SDK's transport context. */
	static McpTransportContext context(HttpServletRequest request) {
		return request.getAttribute(BasketTools.CALLER_KEY) instanceof String owner
				? McpTransportContext.create(Map.of(BasketTools.CALLER_KEY, owner)) : McpTransportContext.EMPTY;
	}

	@Override
	public void doFilter(ServletRequest servletRequest, ServletResponse servletResponse, FilterChain chain)
			throws IOException, ServletException {
		HttpServletRequest request = (HttpServletRequest) servletRequest;
		Decision decision = check(hostname(request.getHeader("Host")), request.getHeader("Origin"),
				request.getHeader("Authorization"));
		if (!decision.allowed()) {
			reject((HttpServletResponse) servletResponse, decision);
			return;
		}
		request.setAttribute(BasketTools.CALLER_KEY, decision.owner());
		chain.doFilter(servletRequest, servletResponse);
	}

	private static void reject(HttpServletResponse response, Decision decision) throws IOException {
		byte[] body = decision.message().getBytes(StandardCharsets.UTF_8);
		response.setStatus(decision.status());
		response.setContentType("text/plain; charset=utf-8");
		response.setContentLength(body.length);
		response.getOutputStream().write(body);
	}

}
