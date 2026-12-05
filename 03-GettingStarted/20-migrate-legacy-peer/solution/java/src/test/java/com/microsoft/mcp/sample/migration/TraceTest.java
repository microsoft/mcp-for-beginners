package com.microsoft.mcp.sample.migration;

import static com.microsoft.mcp.sample.migration.Run.LEGACY;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;

import java.io.IOException;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.json.TypeRef;
import org.junit.jupiter.api.Test;

/**
 * The Java trace guard reaches the same verdict as the Python one on the transcripts
 * the Python lab committed. Mirrors {@code TraceTests} in the Python solution.
 */
class TraceTest {

	private static final TypeRef<Map<String, Object>> RECORD = new TypeRef<>() {
	};

	@Test
	void committedTracesProveOldAndNew() throws IOException {
		List<Map<String, Object>> before = read("before-2025-11-25.jsonl");
		List<Map<String, Object>> after = read("after-2026-07-28.jsonl");
		List<Map<String, Object>> fallback = read("fallback-legacy-peer.jsonl");

		RevisionProof.Proof old = RevisionProof.prove(before);
		assertEquals("legacy", old.era());
		assertEquals(LEGACY, old.version());
		assertEquals(List.of("initialize", "notifications/initialized"), sent(before).subList(0, 2));

		assertEquals(RevisionProof.MODERN, RevisionProof.requireModern(after).version());
		assertEquals("server/discover", sent(after).getFirst());
		assertFalse(sent(after).contains("initialize"));

		assertEquals(LEGACY, RevisionProof.prove(fallback).version());
		Map<String, Object> probeReply = replyTo(fallback, "server/discover");
		assertEquals(-32601, ((Number) WireTrace.asMap(probeReply.get("error")).get("code")).intValue());
	}

	private static Map<String, Object> replyTo(List<Map<String, Object>> records, String method) {
		String id = messages(records, WireTrace.TO_SERVER).stream()
			.filter(message -> method.equals(message.get("method")))
			.map(message -> WireTrace.idKey(message.get("id")))
			.findFirst()
			.orElseThrow();
		return messages(records, WireTrace.TO_CLIENT).stream()
			.filter(message -> message.get("method") == null && id.equals(WireTrace.idKey(message.get("id"))))
			.findFirst()
			.orElseThrow();
	}

	private static List<Map<String, Object>> messages(List<Map<String, Object>> records, String dir) {
		return records.stream()
			.filter(record -> dir.equals(record.get("dir")))
			.map(record -> WireTrace.asMap(record.get("message")))
			.toList();
	}

	private static List<Map<String, Object>> read(String name) throws IOException {
		List<Map<String, Object>> records = new ArrayList<>();
		for (String line : Files.readAllLines(Peers.DIR.resolve("traces").resolve(name))) {
			if (!line.isBlank()) {
				records.add(McpJsonDefaults.getMapper().readValue(line, RECORD));
			}
		}
		return records;
	}

	private static List<String> sent(List<Map<String, Object>> records) {
		return messages(records, WireTrace.TO_SERVER).stream()
			.map(message -> message.get("method"))
			.filter(String.class::isInstance)
			.map(String.class::cast)
			.toList();
	}

}
