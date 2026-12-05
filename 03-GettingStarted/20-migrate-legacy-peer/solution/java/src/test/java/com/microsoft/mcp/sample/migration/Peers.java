package com.microsoft.mcp.sample.migration;

import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;

import io.modelcontextprotocol.client.transport.ServerParameters;

/**
 * Starts the lesson's frozen Python peers from {@code ../python}. They use only the
 * Python standard library, so any Python 3.10 or later works. Set {@code PYTHON} to
 * pick the interpreter; the default is {@code python}.
 */
final class Peers {

	static final Path DIR = Path.of("..", "python").toAbsolutePath().normalize();

	static final String PYTHON = System.getenv().getOrDefault("PYTHON", "python");

	/** The token {@code auth_error_peer.py} expects before it runs {@code get_forecast}. */
	static final Map<String, String> TOKEN = Map.of("WEATHER_TOKEN", "let-me-in");

	/**
	 * No token. The SDK starts the peer with this JVM's whole environment, so a test that
	 * needs the call denied has to clear the variable, not just leave it out.
	 */
	static final Map<String, String> NO_TOKEN = Map.of("WEATHER_TOKEN", "");

	private Peers() {
	}

	static ServerParameters stdio(String script, String... args) {
		return stdio(script, NO_TOKEN, args);
	}

	static ServerParameters stdio(String script, Map<String, String> env, String... args) {
		Path path = DIR.resolve(script);
		assertTrue(Files.isRegularFile(path), "The frozen peer " + path + " is missing.");
		List<String> command = new ArrayList<>();
		command.add("-u");
		command.add(path.toString());
		command.addAll(List.of(args));
		Map<String, String> variables = new LinkedHashMap<>(env);
		variables.put("PYTHONDONTWRITEBYTECODE", "1");
		return ServerParameters.builder(PYTHON).args(command).env(variables).build();
	}

	/** {@code http_peer.py} in a child process. Close it to stop the server. */
	static final class HttpPeer implements AutoCloseable {

		final Process process;

		final String url;

		HttpPeer(int discoverStatus) throws IOException {
			Path path = DIR.resolve("http_peer.py");
			assertTrue(Files.isRegularFile(path), "The frozen peer " + path + " is missing.");
			ProcessBuilder builder = new ProcessBuilder(PYTHON, "-u", path.toString(), "--discover-status",
					String.valueOf(discoverStatus))
				.redirectError(ProcessBuilder.Redirect.INHERIT);
			builder.environment().put("PYTHONDONTWRITEBYTECODE", "1");
			this.process = builder.start();
			BufferedReader out = new BufferedReader(
					new InputStreamReader(this.process.getInputStream(), StandardCharsets.UTF_8));
			String line;
			try {
				line = CompletableFuture.supplyAsync(() -> {
					try {
						return out.readLine();
					}
					catch (IOException ex) {
						return null;
					}
				}).get(10, TimeUnit.SECONDS);
			}
			catch (Exception ex) {
				this.process.destroyForcibly();
				throw new IOException("http_peer.py didn't start within 10 seconds", ex);
			}
			if (line == null || !line.startsWith("Serving ")) {
				this.process.destroyForcibly();
				throw new IOException("http_peer.py printed " + line + " instead of its URL");
			}
			this.url = line.substring("Serving ".length()).split(" ")[0];
		}

		@Override
		public void close() {
			this.process.destroy();
			try {
				if (!this.process.waitFor(5, TimeUnit.SECONDS)) {
					this.process.destroyForcibly();
				}
			}
			catch (InterruptedException ex) {
				this.process.destroyForcibly();
				Thread.currentThread().interrupt();
			}
		}

	}

}
