package com.microsoft.mcp.sample.mrtr;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

import io.modelcontextprotocol.modern.McpSchema.ElicitResult;
import io.modelcontextprotocol.modern.McpSchema.ElicitUrlRequest;
import org.junit.jupiter.api.Test;

class UrlClientTest {

	private static final String LINK = "http://127.0.0.1:8118/connect/abc";

	/** Answers prompts from a script and records everything the person sees. */
	private static final class ScriptedTerminal implements UrlClient.Terminal {

		final Deque<String> answers;

		final List<String> seen = new ArrayList<>();

		ScriptedTerminal(String... answers) {
			this.answers = new ArrayDeque<>(List.of(answers));
		}

		@Override
		public String ask(String prompt) {
			this.seen.add(prompt);
			return this.answers.poll();
		}

		@Override
		public void say(String line) {
			this.seen.add(line);
		}

	}

	@Test
	void inspectUrlHighlightsTheRealDestination() {
		UrlClient.Destination destination = UrlClient.inspectUrl("http://bank.example@127.0.0.1:8118/connect/abc");
		assertEquals("127.0.0.1:8118", destination.host());
		assertEquals(List.of("Text before '@' isn't the destination. Trust only the host shown above.",
				"Loopback HTTP is for local development only."), destination.warnings());
		assertTrue(UrlClient.inspectUrl("https://xn--pple-43d.example/").warnings().get(0).contains("Punycode"));
		assertEquals(List.of("This page isn't HTTPS. Don't enter secrets."),
				UrlClient.inspectUrl("http://example.com/").warnings());
		assertThrows(IllegalArgumentException.class, () -> UrlClient.inspectUrl("javascript:alert(1)"));
		assertThrows(IllegalArgumentException.class, () -> UrlClient.inspectUrl("file:///etc/passwd"));
	}

	@Test
	void plainEscapesControlCodesAndOptionallyNonAscii() {
		assertEquals("a\\u001b[2Jb", UrlClient.plain("a\u001b[2Jb", false));
		assertEquals("\\u0430pple.com", UrlClient.plain("\u0430pple.com", true));
		assertEquals("\u0430pple.com", UrlClient.plain("\u0430pple.com", false));
	}

	@Test
	void onlyOpenStartsTheBrowser() {
		for (String answer : List.of("decline", "cancel", "maybe")) {
			List<String> opened = new ArrayList<>();
			ScriptedTerminal terminal = new ScriptedTerminal(answer);
			ElicitResult result = new UrlClient.UrlModeUser(terminal, opened::add)
				.elicit(new ElicitUrlRequest("Connect", LINK, null));
			assertTrue(opened.isEmpty(), answer);
			assertEquals("decline".equals(answer) ? ElicitResult.Action.DECLINE : ElicitResult.Action.CANCEL,
					result.action());
			assertTrue(terminal.seen.contains("Full URL: " + LINK));
		}
	}

	@Test
	void aRepeatedLinkIsNotOpenedOrConsentedTwice() {
		List<String> opened = new ArrayList<>();
		ScriptedTerminal terminal = new ScriptedTerminal("open", "", "");
		UrlClient.UrlModeUser user = new UrlClient.UrlModeUser(terminal, opened::add);
		assertEquals(ElicitResult.Action.ACCEPT, user.elicit(new ElicitUrlRequest("Connect", LINK, null)).action());
		assertEquals(ElicitResult.Action.ACCEPT, user.elicit(new ElicitUrlRequest("Not yet", LINK, null)).action());
		assertEquals(List.of(LINK), opened);
		assertEquals(1, terminal.seen.stream().filter("open / decline / cancel: "::equals).count());
		assertTrue(terminal.seen.contains("The server says the browser step isn't finished yet."));
	}

}
