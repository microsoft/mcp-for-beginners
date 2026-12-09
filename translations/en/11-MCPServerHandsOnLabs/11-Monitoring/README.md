# Monitoring and observability

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
Start with the telemetry already emitted by
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) and [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Allow 45–90 minutes, excluding setup and provisioning. Complete
[testing](../08-Testing/README.md); the optional cloud exercise also needs
an approved Azure Monitor resource and a separately configured exporter.

## Learning objectives

- Plan Application Insights integration.
- Design structured, privacy-conscious logs.
- Collect meaningful performance metrics.
- Configure actionable alerts.
- Build operational dashboards.
- Establish incident troubleshooting runbooks.

## Observe the implemented local path

The tool operation wrapper measures elapsed time using a monotonic clock and
logs a stable tool name plus duration to stderr. Expected failures log a failure
type; database/provider adapters redact private response details from the
tool-facing error. The process never prints diagnostics onto the MCP stdout
channel.

`tool_finished` means the operation ended, **not** that it succeeded. Correlate
with `tool_failed` and the tool result; don't use the count of finished events
as a success metric. A production exporter should record an explicit bounded
outcome label and request correlation in one event/span.

The report tool also writes a sanitized row count (`sales_summary row_count=N`)
to stderr through the same operator logger. It doesn't send protocol log
notifications, because the MCP logging capability is deprecated in 2026-07-28.
A request that supplies the `io.modelcontextprotocol/logLevel` metadata key
still receives none, and nothing changes operator logging or establishes
persistent logging state.

Run the wire test to observe that behavior. It captures the server's stderr
and checks that stdout carries only JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

These are operational signals, not an audit-grade durable event store or
independent proof of authorization. Never include SQL values, raw prompts,
vectors, tokens, DSNs, customer data, or sensitive tool results in telemetry.

## Add Application Insights as an explicit exercise

An **exporter** sends telemetry from an application to an observability service.
Application Insights is the Azure service used for this optional exercise.
A **histogram** groups measurements into ranges, helping show their distribution.

For an approved Azure environment, follow the current
[Azure Monitor OpenTelemetry Python guidance](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Choose and pin a compatible Azure Monitor distribution in a separate reviewed
dependency change, then configure it once at process startup. This local app
doesn't install a cloud exporter or pretend to have transmitted telemetry.

1. Identify the approved Application Insights resource and retention/access
   policy. Supply exporter configuration through protected process settings.
1. Instrument tool entry/exit, pool acquisition, SQL execution, and provider
   calls with parent/child spans. Don't record database statements or request
   bodies containing sensitive values.
1. Map local outcome/duration events to counters and histograms with bounded
   tool/status labels. Keep store/customer/product IDs out of metric labels.
1. Verify context propagation on concurrent requests and cancellation; no user
   or tenant context should remain attached to a reused connection/task.
1. Generate a synthetic success, denied store, timeout, and provider failure.
   Confirm receipt, redaction, sampling, and flush/shutdown behavior.

This exercise requires you to install and configure an exporter and confirm
that Application Insights receives the events. Follow the installed
SDK/exporter's current APIs rather than copying speculative instrumentation.

## Choose metrics that answer operational questions

| Question | Signal | Check before alerting |
| --- | --- | --- |
| Are users getting reports? | Calls by tool/outcome and error ratio | Minimum request count and missing telemetry |
| Is the database saturated? | Pool wait and command duration | Replica count, pool maximum and DB connection limit |
| Is search slowing down? | Provider latency/429s and query duration | Quota, vector corpus size and index plan |
| Is a boundary being probed? | Denied store/token/origin events | Correlation and false positives without exposing secrets |
| Did a release regress? | Latency/error comparison by revision | Similar request mix, window and sample size |

A dashboard should show request volume, errors, latency percentiles, database
wait, provider throttling, and deployment revision. Distinguish zero activity
from absent telemetry. Use measured baselines and service-level objectives,
not made-up percentage/latency thresholds copied from a sample.

## Build an actionable runbook

For each alert, record the affected service, severity, owner, triage query,
safe mitigation, escalation route, and recovery verification.

For elevated tool errors, compare tool outcomes with pool/provider failures.
For slow responses, separate pool acquisition, database time, embedding time,
and host/gateway time. For an isolation concern, restrict access through the
approved process and preserve sanitized evidence; never disable RLS to restore
availability.

An exporter failure must not silently look like healthy inactivity. Monitor
export/flush failures independently and define a bounded buffering/drop policy.
Audit and monitoring credentials must have least privilege and limited retention.

## Exercise

Capture a local successful report, a denied store, and a dependency failure
without recording private arguments. Draft a dashboard and alert rule from
those event fields. For the cloud exercise, observe the same synthetic cases
in the intended resource.

Check your understanding: `tool_finished` includes both successful and failed
operations. It cannot by itself serve as a success counter.

## What you learned

Telemetry is useful when it preserves request boundaries, privacy, and outcome
meaning. [Previous: deployment](../10-Deployment/README.md) |
[Next: best practices](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->