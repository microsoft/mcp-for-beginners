package com.microsoft.mcp.sample.migration;

import java.util.Map;

/**
 * What happened when the client tried a feature. It keeps "the peer doesn't offer this"
 * apart from "the peer offered it and the call went wrong".
 * @param status {@code ok}, {@code unsupported} (never sent) or {@code failed} (sent,
 * and the peer or the result was wrong)
 * @param detail why, in words
 * @param structured the structured result of a successful tool call, or {@code null}
 */
public record Outcome(String status, String detail, Map<String, Object> structured) {

	public static Outcome ok(String detail, Map<String, Object> structured) {
		return new Outcome("ok", detail, structured);
	}

	public static Outcome unsupported(String detail) {
		return new Outcome("unsupported", detail, null);
	}

	public static Outcome failed(String detail) {
		return new Outcome("failed", detail, null);
	}

}
