package com.microsoft.mcp.sample.migration;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

import io.modelcontextprotocol.modern.McpSchema;

/**
 * Decides from the wire alone which protocol revision a trace used. It reads only the
 * raw messages in a {@link WireTrace}, never what an SDK reported, so it catches a client
 * that quietly ran an old revision.
 */
public final class RevisionProof {

	/** The revision this lab requires. */
	public static final String MODERN = McpSchema.LATEST_PROTOCOL_VERSION;

	private RevisionProof() {
	}

	/**
	 * What the trace proves.
	 * @param era {@code modern}, {@code legacy}, {@code unproven} or {@code conflict}
	 * @param version the proven protocol version, or {@code null}
	 * @param detail the evidence, in words
	 */
	public record Proof(String era, String version, String detail) {
	}

	/**
	 * <ul>
	 * <li>Legacy: an {@code initialize} request got a result, and nothing was
	 * discovered.</li>
	 * <li>Modern: a {@code server/discover} request got a DiscoverResult, nothing was
	 * initialized, and every later request carried the same {@code _meta} version.</li>
	 * <li>Unproven: requests were answered, but neither a handshake nor discovery
	 * succeeded. That's what a pinned client talking to a lax old server looks like.</li>
	 * </ul>
	 */
	public static Proof prove(List<Map<String, Object>> records) {
		Map<String, Map<String, Object>> requests = new LinkedHashMap<>();
		Map<String, Map<String, Object>> replies = new HashMap<>();
		List<String> order = new ArrayList<>();
		for (Map<String, Object> record : records) {
			Map<String, Object> message = WireTrace.asMap(record.get("message"));
			String id = WireTrace.idKey(message.get("id"));
			if (id == null) {
				continue;
			}
			if (WireTrace.TO_SERVER.equals(record.get("dir")) && message.get("method") != null) {
				requests.put(id, message);
				order.add(id);
			}
			else if (WireTrace.TO_CLIENT.equals(record.get("dir"))
					&& (message.get("result") != null || message.get("error") != null)) {
				replies.put(id, message);
			}
		}

		List<String> initialized = new ArrayList<>();
		List<String> discovered = new ArrayList<>();
		for (String id : order) {
			Object result = replies.getOrDefault(id, Map.of()).get("result");
			String method = (String) requests.get(id).get("method");
			if ("initialize".equals(method) && result != null) {
				initialized.add(id);
			}
			if (McpSchema.METHOD_SERVER_DISCOVER.equals(method) && WireTrace.asMap(result).containsKey("supportedVersions")) {
				discovered.add(id);
			}
		}
		if (!initialized.isEmpty() && !discovered.isEmpty()) {
			return new Proof("conflict", null, "both initialize and server/discover succeeded");
		}
		if (!initialized.isEmpty()) {
			Object version = WireTrace.asMap(replies.get(initialized.getLast()).get("result")).get("protocolVersion");
			return new Proof("legacy", (String) version, "initialize negotiated " + version);
		}
		if (!discovered.isEmpty()) {
			String probe = discovered.getLast();
			Set<String> stamped = new TreeSet<>();
			boolean unstamped = false;
			int later = 0;
			for (String id : order.subList(order.indexOf(probe) + 1, order.size())) {
				Map<String, Object> request = requests.get(id);
				if (McpSchema.METHOD_SERVER_DISCOVER.equals(request.get("method"))) {
					continue;
				}
				later++;
				String version = metaVersion(request);
				if (version == null) {
					unstamped = true;
				}
				else {
					stamped.add(version);
				}
			}
			if (later == 0) {
				return new Proof("modern", metaVersion(requests.get(probe)),
						"server/discover succeeded; no later requests");
			}
			if (stamped.size() == 1 && !unstamped) {
				String version = stamped.iterator().next();
				return new Proof("modern", version,
						"server/discover succeeded and every later request carried " + version);
			}
			List<String> mixed = new ArrayList<>(stamped);
			if (unstamped) {
				mixed.add("None");
			}
			return new Proof("conflict", null, "later requests carried mixed versions: " + mixed);
		}
		if (order.stream().anyMatch(replies::containsKey)) {
			return new Proof("unproven", null, "requests were answered, but no handshake or discovery succeeded");
		}
		return new Proof("unproven", null, "the peer never answered");
	}

	/** Fails unless the trace proves {@link #MODERN} ran. Use it as a CI guard. */
	public static Proof requireModern(List<Map<String, Object>> records) {
		return requireModern(records, MODERN);
	}

	/** Fails unless the trace proves {@code version} ran. */
	public static Proof requireModern(List<Map<String, Object>> records, String version) {
		Proof proof = prove(records);
		if (!"modern".equals(proof.era()) || !version.equals(proof.version())) {
			throw new NegotiationException.SilentDowngrade("expected " + version + " on the wire, but the trace shows "
					+ proof.era() + ": " + proof.detail());
		}
		return proof;
	}

	private static String metaVersion(Map<String, Object> request) {
		Map<String, Object> meta = WireTrace.asMap(WireTrace.asMap(request.get("params")).get("_meta"));
		return meta.get(McpSchema.MetaKeys.PROTOCOL_VERSION) instanceof String version ? version : null;
	}

}
