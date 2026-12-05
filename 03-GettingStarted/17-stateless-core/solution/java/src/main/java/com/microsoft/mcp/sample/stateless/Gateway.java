package com.microsoft.mcp.sample.stateless;

import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.atomic.AtomicInteger;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

/**
 * A round-robin load balancer with no affinity: consecutive requests from one client
 * land on different replicas, so nothing may live in a connection or a session.
 */
final class Gateway implements AutoCloseable {

	private static final int MAX_BODY = 16 * 1024 * 1024;

	// Hop-by-hop headers, and the ones the JDK client sets itself.
	private static final Set<String> SKIPPED = Set.of("host", "content-length", "connection", "keep-alive",
			"transfer-encoding", "te", "trailer", "upgrade", "expect", "proxy-connection");

	private final List<Integer> replicaPorts;

	private final List<String> replicaNames;

	private final AtomicInteger next = new AtomicInteger();

	private final ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();

	private final HttpClient http = HttpClient.newBuilder()
		.version(HttpClient.Version.HTTP_1_1)
		.connectTimeout(Duration.ofSeconds(10))
		.executor(this.executor)
		.build();

	private final HttpServer server;

	Gateway(int port, List<String> replicaNames, List<Integer> replicaPorts) throws IOException {
		this.replicaNames = List.copyOf(replicaNames);
		this.replicaPorts = List.copyOf(replicaPorts);
		this.server = HttpServer.create(new InetSocketAddress(InetAddress.getByName("127.0.0.1"), port), 0);
		this.server.setExecutor(this.executor);
		this.server.createContext("/", this::handle);
		this.server.start();
	}

	int port() {
		return this.server.getAddress().getPort();
	}

	private void handle(HttpExchange exchange) throws IOException {
		try {
			var headers = exchange.getRequestHeaders();
			LocalBoundary.Decision decision = LocalBoundary.check(LocalBoundary.hostname(headers.getFirst("Host")),
					headers.containsKey("Origin"), headers.getFirst("Authorization"));
			if (!decision.allowed()) {
				send(exchange, decision.status(), "text/plain; charset=utf-8", null,
						decision.message().getBytes(StandardCharsets.UTF_8));
				return;
			}
			byte[] body;
			try (InputStream in = exchange.getRequestBody()) {
				body = in.readNBytes(MAX_BODY + 1);
			}
			if (body.length > MAX_BODY) {
				send(exchange, 413, "text/plain; charset=utf-8", null,
						"Request body too large".getBytes(StandardCharsets.UTF_8));
				return;
			}
			int index = Math.floorMod(this.next.getAndIncrement(), this.replicaPorts.size());
			HttpRequest.Builder forward = HttpRequest
				.newBuilder(URI.create("http://127.0.0.1:" + this.replicaPorts.get(index)
						+ exchange.getRequestURI().getRawPath()))
				.timeout(Duration.ofSeconds(60))
				.method(exchange.getRequestMethod(), HttpRequest.BodyPublishers.ofByteArray(body));
			for (Map.Entry<String, List<String>> header : headers.entrySet()) {
				if (SKIPPED.contains(header.getKey().toLowerCase(Locale.ROOT))) {
					continue;
				}
				for (String value : header.getValue()) {
					forward.header(header.getKey(), value);
				}
			}
			HttpResponse<byte[]> reply;
			try {
				reply = this.http.send(forward.build(), HttpResponse.BodyHandlers.ofByteArray());
			}
			catch (InterruptedException ex) {
				Thread.currentThread().interrupt();
				throw new IOException(ex);
			}
			send(exchange, reply.statusCode(), reply.headers().firstValue("content-type").orElse("text/plain"),
					this.replicaNames.get(index), reply.body());
		}
		catch (IllegalArgumentException ex) {
			// A header the JDK client refuses to forward.
			send(exchange, 400, "text/plain; charset=utf-8", null, "Bad request".getBytes(StandardCharsets.UTF_8));
		}
		finally {
			exchange.close();
		}
	}

	private static void send(HttpExchange exchange, int status, String contentType, String replica, byte[] body)
			throws IOException {
		exchange.getResponseHeaders().set("Content-Type", contentType);
		if (replica != null) {
			exchange.getResponseHeaders().set("X-Replica", replica);
		}
		boolean empty = body.length == 0 || status == 204 || status == 304
				|| "HEAD".equalsIgnoreCase(exchange.getRequestMethod());
		exchange.sendResponseHeaders(status, empty ? -1 : body.length);
		if (!empty) {
			try (OutputStream out = exchange.getResponseBody()) {
				out.write(body);
			}
		}
	}

	@Override
	public void close() {
		this.server.stop(0);
		this.http.close();
		this.executor.close();
	}

}
