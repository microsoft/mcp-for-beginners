/**
 * Run every scenario against fresh in-memory fixtures and print one JSON report.
 *
 * Teaching fixtures only: keys are generated at startup and nothing leaves the
 * process. Run `npm run build` first, then `npm start`.
 */
import { auditNoBroadening } from "./audit.js";
import { SCENARIOS } from "./scenarios.js";

const report: Record<string, unknown> = {};
for (const [name, run] of Object.entries(SCENARIOS)) {
  const { summary, world } = run();
  // Every scenario must pass the same no-broadening audit as the tests.
  auditNoBroadening(world);
  report[name] = summary;
}
console.log(JSON.stringify(report, null, 2));
