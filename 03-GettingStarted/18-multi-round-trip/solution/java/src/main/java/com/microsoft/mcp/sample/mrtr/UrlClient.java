package com.microsoft.mcp.sample.mrtr;

import java.awt.Desktop;
import java.io.BufferedReader;
import java.io.File;
import java.io.IOException;
import java.io.InputStreamReader;
import java.net.URI;
import java.net.URISyntaxException;
import java.nio.charset.Charset;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.function.Predicate;

import io.modelcontextprotocol.client.transport.ServerParameters;
import io.modelcontextprotocol.modern.McpSchema.CallToolOutcome;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.DiscoverResult;
import io.modelcontextprotocol.modern.McpSchema.ElicitInputRequest;
import io.modelcontextprotocol.modern.McpSchema.ElicitResult;
import io.modelcontextprotocol.modern.McpSchema.ElicitUrlRequest;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.InputRequest;
import io.modelcontextprotocol.modern.McpSchema.InputRequiredResult;
import io.modelcontextprotocol.modern.McpSchema.MetaKeys;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.McpSyncClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.client.transport.McpHttpRequestCustomizer;
import io.modelcontextprotocol.modern.client.transport.StdioMcpClientTransport;

/**
 * Shows the exact URL, asks before opening it, and never fetches it itself. A Java port of
 * {@code url_client.py} for the 2026-07-28 URL-mode elicitation lab.
 */
public final class UrlClient {

	static final int MAX_ROUNDS = 5;

	private static final Set<String> LOOPBACK = Set.of("127.0.0.1", "localhost", "::1");

	private static final Implementation CLIENT_INFO = Implementation.builder("url-mode-java-client", "1.0.0")
		.build();

	private UrlClient() {
	}

	/** Reads the person's answers and shows the client's lines. */
	interface Terminal {

		/** Returns the typed line, or {@code null} at end of input. */
		String ask(String prompt);

		void say(String line);

	}

	/** The destination to highlight and any warnings about the URL. */
	record Destination(String host, List<String> warnings) {
	}

	/** Stops server text from sending terminal control codes; optionally exposes look-alike letters. */
	static String plain(String text, boolean asciiOnly) {
		StringBuilder out = new StringBuilder();
		text.codePoints().forEach(c -> {
			if (printable(c) && (c < 0x80 || !asciiOnly)) {
				out.appendCodePoint(c);
			}
			else {
				out.append(String.format(Locale.ROOT, "\\u%04x", c));
			}
		});
		return out.toString();
	}

	private static boolean printable(int c) {
		if (c == ' ') {
			return true;
		}
		return switch (Character.getType(c)) {
			case Character.CONTROL, Character.FORMAT, Character.SURROGATE, Character.PRIVATE_USE,
					Character.UNASSIGNED, Character.LINE_SEPARATOR, Character.PARAGRAPH_SEPARATOR,
					Character.SPACE_SEPARATOR ->
				false;
			default -> true;
		};
	}

	/**
	 * Returns the destination to highlight and any warnings. Reads text only; never connects.
	 * @throws IllegalArgumentException if the URL can't be opened
	 */
	static Destination inspectUrl(String url) {
		URI uri;
		try {
			uri = new URI(url);
		}
		catch (URISyntaxException error) {
			throw new IllegalArgumentException("the URL isn't valid");
		}
		String scheme = uri.getScheme() == null ? "" : uri.getScheme().toLowerCase(Locale.ROOT);
		// A non-ASCII host makes java.net.URI fall back to a registry authority, so parse it here.
		String authority = uri.getRawAuthority();
		if (!Set.of("http", "https").contains(scheme) || authority == null) {
			throw new IllegalArgumentException("only http and https URLs with a host can be opened");
		}
		int at = authority.lastIndexOf('@');
		String hostAndPort = authority.substring(at + 1);
		String host = hostAndPort;
		if (host.startsWith("[")) {
			int end = host.indexOf(']');
			host = end > 0 ? host.substring(1, end) : "";
		}
		else if (host.lastIndexOf(':') >= 0) {
			host = host.substring(0, host.lastIndexOf(':'));
		}
		host = host.toLowerCase(Locale.ROOT);
		if (host.isEmpty()) {
			throw new IllegalArgumentException("only http and https URLs with a host can be opened");
		}
		List<String> warnings = new ArrayList<>();
		if (at >= 0) {
			warnings.add("Text before '@' isn't the destination. Trust only the host shown above.");
		}
		boolean ascii = host.chars().allMatch(c -> c < 0x80);
		if (!ascii || List.of(host.split("\\.")).stream().anyMatch(label -> label.startsWith("xn--"))) {
			warnings.add("The host uses Punycode or non-ASCII characters and might imitate another site.");
		}
		if ("http".equals(scheme)) {
			warnings.add(LOOPBACK.contains(host) ? "Loopback HTTP is for local development only."
					: "This page isn't HTTPS. Don't enter secrets.");
		}
		return new Destination(hostAndPort, List.copyOf(warnings));
	}

	/** Answers URL-mode input requests on behalf of the person at this terminal. */
	static final class UrlModeUser {

		private final Terminal terminal;

		private final Predicate<String> browser;

		private final Set<String> opened = new HashSet<>();

		String server = "The server";

		UrlModeUser(Terminal terminal, Predicate<String> browser) {
			this.terminal = terminal;
			this.browser = browser;
		}

		ElicitResult elicit(ElicitUrlRequest request) {
			if (this.opened.contains(request.url())) {
				this.terminal.say("The server says the browser step isn't finished yet.");
			}
			else {
				Destination destination;
				try {
					destination = inspectUrl(request.url());
				}
				catch (IllegalArgumentException error) {
					this.terminal.say("Cancelled: " + error.getMessage() + ".");
					return ElicitResult.cancel();
				}
				String choice = consent(request.message(), request.url(), destination);
				if (!"open".equals(choice)) {
					return "decline".equals(choice) ? ElicitResult.decline() : ElicitResult.cancel();
				}
				this.opened.add(request.url());
				if (!this.browser.test(request.url())) {
					this.terminal.say("Couldn't start a browser. Copy the full URL above into your browser.");
				}
			}
			if ("cancel".equals(answer("Finish in the browser, then press Enter to retry (or type cancel): "))) {
				return ElicitResult.cancel();
			}
			// Accept means "I consented and want you to check"; the server decides the outcome.
			return new ElicitResult(ElicitResult.Action.ACCEPT, null);
		}

		private String consent(String message, String url, Destination destination) {
			this.terminal.say(this.server + " asks you to open a page in your browser.");
			this.terminal.say("Reason: " + plain(message, false));
			this.terminal.say("Full URL: " + plain(url, true));
			this.terminal.say("Destination: >>> " + plain(destination.host(), true) + " <<<");
			destination.warnings().forEach(warning -> this.terminal.say("Warning: " + warning));
			String answer = answer("open / decline / cancel: ");
			if ("open".equals(answer) || "decline".equals(answer)) {
				return answer;
			}
			this.terminal.say("Cancelled; unrecognized input is never consent.");
			return "cancel";
		}

		private String answer(String prompt) {
			String line = this.terminal.ask(prompt);
			// End of input is never consent, and stops the wait.
			return line == null ? "cancel" : line.strip().toLowerCase(Locale.ROOT);
		}

	}

	/**
	 * Calls a tool, answering URL-mode input requests, and retries the original call with
	 * the same arguments and the server's exact requestState until the result is final.
	 */
	static String callWithBrowserStep(McpSyncClient client, UrlModeUser user, String name,
			Map<String, Object> arguments) {
		// The handler makes each request declare elicitation.url; callOnce() leaves the rounds to this loop.
		McpSyncClient.ToolSpec call = client.tool(name).arguments(arguments).urlElicitation(user::elicit);
		CallToolOutcome outcome = call.callOnce();
		for (int round = 0; round < MAX_ROUNDS; round++) {
			if (outcome instanceof CallToolResult result) {
				Object first = result.content().get(0);
				String text = first instanceof TextContent content ? content.text() : String.valueOf(first);
				return (Boolean.TRUE.equals(result.isError()) ? "error: " : "complete: ") + text;
			}
			InputRequiredResult inputRequired = (InputRequiredResult) outcome;
			user.terminal.say("input_required: original request has ended");
			Map<String, Object> responses = new LinkedHashMap<>();
			Map<String, InputRequest> requests = inputRequired.inputRequests() == null ? Map.of()
					: inputRequired.inputRequests();
			requests.forEach((key, request) -> {
				if (!(request instanceof ElicitInputRequest elicit)) {
					throw new IllegalStateException("Unsupported input request");
				}
				if (elicit.params() instanceof ElicitUrlRequest url) {
					responses.put(key, user.elicit(url));
				}
				else {
					user.terminal.say("This client handles URL-mode requests only; cancelling.");
					responses.put(key, ElicitResult.cancel());
				}
			});
			outcome = call.inputResponses(responses.isEmpty() ? null : responses)
				.requestState(inputRequired.requestState())
				.callOnce();
		}
		throw new IllegalStateException("Too many input rounds; stopping");
	}

	static String run(McpClientTransport transport, String label, String city, UrlModeUser user) {
		McpSyncClient client = McpClient.sync(transport).clientInfo(CLIENT_INFO).build();
		DiscoverResult discovery = client.discover();
		user.server = "Server \"" + plain(serverName(discovery), false) + "\" (" + label + ")";
		String outcome = callWithBrowserStep(client, user, "demo_forecast", Map.of("city", city));
		user.terminal.say(outcome);
		return outcome;
	}

	private static String serverName(DiscoverResult discovery) {
		if (discovery.meta() != null && discovery.meta().get(MetaKeys.SERVER_INFO) instanceof Map<?, ?> info
				&& info.get("name") instanceof String name) {
			return name;
		}
		return "Unnamed server";
	}

	private static Terminal console() {
		Charset charset = Charset.forName(System.getProperty("stdin.encoding", Charset.defaultCharset().name()));
		BufferedReader in = new BufferedReader(new InputStreamReader(System.in, charset));
		return new Terminal() {
			@Override
			public String ask(String prompt) {
				System.out.print(prompt);
				System.out.flush();
				try {
					return in.readLine();
				}
				catch (IOException error) {
					return null;
				}
			}

			@Override
			public void say(String line) {
				System.out.println(line);
				System.out.flush();
			}
		};
	}

	private static boolean openBrowser(String url) {
		try {
			if (Desktop.isDesktopSupported() && Desktop.getDesktop().isSupported(Desktop.Action.BROWSE)) {
				Desktop.getDesktop().browse(new URI(url));
				return true;
			}
		}
		catch (IOException | URISyntaxException | UnsupportedOperationException error) {
			// Fall through: the person copies the URL instead.
		}
		return false;
	}

	public static void main(String[] args) throws Exception {
		String url = null;
		String city = "Seattle";
		String python = "python";
		boolean noBrowser = false;
		for (int i = 0; i < args.length; i++) {
			switch (args[i]) {
				case "--url" -> url = args[++i];
				case "--city" -> city = args[++i];
				case "--python" -> python = args[++i];
				case "--no-browser" -> noBrowser = true;
				default -> throw new IllegalArgumentException("Unknown argument: " + args[i]);
			}
		}
		Terminal terminal = console();
		Predicate<String> browser = noBrowser ? link -> {
			terminal.say("Copy the full URL above into your browser.");
			return true;
		} : UrlClient::openBrowser;
		UrlModeUser user = new UrlModeUser(terminal, browser);
		if (url != null) {
			run(HttpClientMcpTransport.builder(url)
				.requestCustomizer(McpHttpRequestCustomizer
					.fromSync((request, headers, context) -> headers.set("Authorization", "Bearer local-alice")))
				.build(), url, city, user);
			return;
		}
		Path server = Path.of("..", "python", "url_server.py").toAbsolutePath().normalize();
		if (!Files.isRegularFile(server)) {
			throw new IllegalStateException("Run from solution/java, or pass --url for an HTTP server");
		}
		// The OS looks up a bare name such as "python" on PATH; resolve a path here so it doesn't depend on the OS.
		String command = python.contains("/") || python.contains(File.separator)
				? Path.of(python).toAbsolutePath().normalize().toString() : python;
		try (StdioMcpClientTransport transport = StdioMcpClientTransport
			.builder(ServerParameters.builder(command).args(server.toString()).build())
			.stderrConsumer(System.err::println)
			.start()) {
			run(transport, "STDIO: url_server.py", city, user);
		}
	}

}
