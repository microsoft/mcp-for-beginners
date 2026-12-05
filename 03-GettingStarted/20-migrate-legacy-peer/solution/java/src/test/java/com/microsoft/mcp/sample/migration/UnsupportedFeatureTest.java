package com.microsoft.mcp.sample.migration;

import static com.microsoft.mcp.sample.migration.Run.LEGACY;
import static com.microsoft.mcp.sample.migration.Run.MODERN;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;

import java.util.List;
import java.util.Map;
import java.util.function.Supplier;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * A feature the peer doesn't advertise is reported as unsupported and never sent. It's
 * not a failure, and it's not a reason to change eras. Mirrors
 * {@code UnsupportedTests} in the Python solution.
 */
@Timeout(60)
class UnsupportedFeatureTest {

	@Test
	void unsupportedFeatureIsReportedNotFailed() {
		Map<String, Supplier<Run>> peers = Map.of("modern",
				() -> Run.stdio(Peers.stdio("auth_error_peer.py", Peers.TOKEN), Run.strict()), "legacy",
				() -> Run.stdio(Peers.stdio("legacy_peer.py"), Run.allowLegacy()));
		peers.forEach((era, peer) -> {
			try (Run run = peer.get()) {
				run.assertNegotiated(era, "modern".equals(era) ? MODERN : LEGACY);
				int before = run.sent().size();

				assertEquals(Outcome.unsupported("the peer doesn't advertise the resources capability"),
						Exercise.tryResources(run.connection()), era);
				assertEquals(Outcome.unsupported("the peer doesn't list a tool named 'get_alerts'"),
						Exercise.tryTool(run.connection(), "get_alerts", Run.SEATTLE), era);

				List<String> after = run.sent().subList(before, run.sent().size());
				assertEquals(List.of("tools/list"), after, era);
				assertFalse(run.sent().contains("resources/list"), era);
				assertFalse(run.sent().contains("tools/call"), era);
			}
		});
	}

}
