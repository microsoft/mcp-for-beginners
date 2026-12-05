package com.microsoft.mcp.sample.migration;

import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.CopyOnWriteArrayList;

import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.json.TypeRef;

/**
 * Everything both clients put on the wire and got back, in order, plus the decisions the
 * lab's policy made along the way. Each record is a map, so it matches the JSON traces
 * the Python lab writes:
 * <ul>
 * <li>{@code {"dir": "client->server", "message": {...}}} for a sent message</li>
 * <li>{@code {"dir": "server->client", "message": {...}}} for a received message</li>
 * <li>{@code {"event": "fallback", ...}} for a policy decision</li>
 * </ul>
 */
public final class WireTrace {

	public static final String TO_SERVER = "client->server";

	public static final String TO_CLIENT = "server->client";

	private static final TypeRef<Map<String, Object>> MAP = new TypeRef<>() {
	};

	private final List<Map<String, Object>> records = new CopyOnWriteArrayList<>();

	/** Records a message the client sent. Accepts modern and legacy SDK messages. */
	public void sent(Object message) {
		this.records.add(Map.of("dir", TO_SERVER, "message", toMap(message)));
	}

	/** Records a message the client received. Accepts modern and legacy SDK messages. */
	public void received(Object message) {
		this.records.add(Map.of("dir", TO_CLIENT, "message", toMap(message)));
	}

	/** Records a policy decision such as {@code fallback} or {@code http-status}. */
	public void event(String name, Map<String, Object> detail) {
		Map<String, Object> record = new LinkedHashMap<>(detail);
		record.put("event", name);
		this.records.add(Collections.unmodifiableMap(record));
	}

	public List<Map<String, Object>> records() {
		return List.copyOf(this.records);
	}

	/** The methods the client put on the wire, in order, including notifications. */
	public List<String> sent() {
		List<String> methods = new ArrayList<>();
		for (Map<String, Object> message : messages(TO_SERVER)) {
			if (message.get("method") instanceof String method) {
				methods.add(method);
			}
		}
		return methods;
	}

	/** The peer's reply to the last {@code method} request, or {@code null}. */
	public Map<String, Object> replyTo(String method) {
		String id = null;
		for (Map<String, Object> message : messages(TO_SERVER)) {
			if (method.equals(message.get("method")) && message.get("id") != null) {
				id = idKey(message.get("id"));
			}
		}
		if (id == null) {
			return null;
		}
		for (Map<String, Object> message : messages(TO_CLIENT)) {
			if (message.get("method") == null && id.equals(idKey(message.get("id")))) {
				return message;
			}
		}
		return null;
	}

	/** The details of every {@code name} event, without the event name itself. */
	public List<Map<String, Object>> events(String name) {
		List<Map<String, Object>> found = new ArrayList<>();
		for (Map<String, Object> record : this.records) {
			if (name.equals(record.get("event"))) {
				Map<String, Object> detail = new LinkedHashMap<>(record);
				detail.remove("event");
				found.add(detail);
			}
		}
		return found;
	}

	private List<Map<String, Object>> messages(String dir) {
		List<Map<String, Object>> found = new ArrayList<>();
		for (Map<String, Object> record : this.records) {
			if (dir.equals(record.get("dir"))) {
				found.add(asMap(record.get("message")));
			}
		}
		return found;
	}

	/**
	 * JSON-RPC ids compare by value, but a sent id can be a {@code Long} while the parsed
	 * reply's id is an {@code Integer}.
	 */
	static String idKey(Object id) {
		return id == null ? null : (id instanceof Number ? "n:" : "s:") + id;
	}

	@SuppressWarnings("unchecked")
	static Map<String, Object> asMap(Object value) {
		return value instanceof Map<?, ?> map ? (Map<String, Object>) map : Map.of();
	}

	private static Map<String, Object> toMap(Object message) {
		return Collections.unmodifiableMap(McpJsonDefaults.getMapper().convertValue(message, MAP));
	}

}
