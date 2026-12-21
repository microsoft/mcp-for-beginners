# Monitoring and observability

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and Inspector wey optional **2.18.0**.
Start wit di telemetry wey
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) and [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Allow 45–90 minutes, no count setup and provisioning. Complete
[testing](../08-Testing/README.md); di optional cloud exercise still need
one Azure Monitor resource wey dem approve and exporter wey dem configure separately.

## Wetin you go learn

- Plan how to connect Application Insights.
- Design logs wey get clear structure and protect privacy.
- Collect performance metrics wey get meaning.
- Set up alerts wey go help take action.
- Build dashboards for operations.
- Set up runbooks to troubleshoot incidents.

## Observe di local path wey dem don implement

Di tool operation wrapper dey measure how long e take wit monotonic clock and
e dey log stable tool name plus duration to stderr. If failure wey dem expect happen, e dey log di failure
type; database/provider adapters dey remove private response details from di
error wey go reach di tool. Di process no dey print diagnostics for MCP stdout
channel.

`tool_finished` mean say di operation don end, **no be** say e succeed. Match am wit
and di tool result; no use how many events don finish `tool_failed` as success metric. Production exporter suppose record clear outcome label wey get limit and request correlation for one event
A
outcome label and request correlation for one event/span.

Di report tool still dey write sanitized row count (`sales_summary row_count=N`)
to stderr through di same operator logger. E no dey send protocol log
notifications, because MCP logging capability no dey recommended again for 2026-07-28.
Request wey provide di `io.modelcontextprotocol/logLevel` metadata key
still no go receive any, and nothing go change operator logging or set up
logging state wey dey last.

Run di wire test to see how e dey behave. E dey capture server stderr
and check say na only JSON-RPC dey pass through stdout:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Dis na operational signals, dem no be durable event store wey qualify for audit or
independent proof of authorization. No ever put SQL values, raw prompts,
vectors, tokens, DSNs, customer data, or sensitive tool results inside telemetry.

## Add Application Insights as exercise wey dem choose to do

An **exporter** dey send telemetry from application go observability service.
Application Insights na di Azure service wey dem use for dis optional exercise.
One **histogram** dey group measurements into ranges, so e dey help show how dem spread.

For Azure environment wey dem approve, follow di current
[Azure Monitor OpenTelemetry Python guidance](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Choose and pin Azure Monitor distribution wey go work, inside separate dependency change wey dem don review,
then configure am once when process start. Dis local app
no dey install cloud exporter or pretend say e don send telemetry.

1. Find di Application Insights resource wey dem approve and di retention/access
   policy. Give exporter configuration through process settings wey dem protect.
1. Instrument when tool start/and end, pool acquisition, SQL execution, and provider
   calls wit parent/and child spans. No record database statements or request
   bodies wey get sensitive values.
1. Match local outcome/and duration events to counters and histograms wey get limited
   tool/and status labels. Keep store/customer/and product IDs out of metric labels.
1. Check say context dey pass through concurrent requests and cancellation; no user
   or tenant context suppose remain connected to connection wey dem reuse/task.
1. Generate synthetic success, store denial, timeout, and provider failure.
   Confirm say dem receive am, redaction, sampling, and flush/behavior for shutdown.

Dis exercise need you to install and configure exporter and confirm
say Application Insights dey receive di events. Follow di SDK wey dem install
SDK/exporter current APIs instead of copying instrumentation wey dem never confirm.

## Choose metrics wey go answer questions about operations

| Question | Signal | Check before you set alert |
| --- | --- | --- |
| Users dey get reports? | Calls by tool/outcome and error ratio | Minimum request count and missing telemetry |
| Database don full capacity? | Pool wait and command duration | Replica count, pool maximum and DB connection limit |
| Search dey slow down? | Provider latency/429s and query duration | Quota, vector corpus size and index plan |
| Person dey probe one boundary? | Store denial/token/origin events | Correlation and false positives, without showing secrets |
| One release cause problem? | Latency/and error comparison by revision | Similar request mix, time window and sample size |

Dashboard suppose show request volume, errors, latency percentiles, database
wait, provider throttling, and deployment revision. Make e clear say zero activity different from
telemetry wey no dey show. Use measured baselines and service-level objectives,
no be percentage/latency thresholds wey dem copy from sample without checking.

## Build runbook wey go help take action

For each alert, write down di service wey e affect, severity, owner, triage query,
safe mitigation, escalation route, and how to confirm recovery.

If tool errors plenty, compare tool outcomes wit pool/and provider failures.
For slow responses, separate pool acquisition, database time, embedding time,
and host/gateway time. If isolation fit be problem, restrict access through di
process wey dem approve and keep sanitized evidence; no ever disable RLS to restore
availability.

Exporter failure no suppose quietly look like say nothing dey happen and everything dey fine. Monitor
export/and flush failures separately, and define clear buffering/drop policy.
Audit and monitoring credentials suppose get only di access wey dem need and short retention.

## Exercise

Capture local successful report, store denial, and dependency failure
without recording private arguments. Draft dashboard and alert rule using
those event fields. For cloud exercise, observe di same synthetic cases
inside di resource wey dem plan to use.

Check wetin you understand: `tool_finished` dey include both successful and failed
operations. E no fit serve as success counter by itself.

## Wetin you don learn

Telemetry dey useful when e protect request boundaries, privacy, and meaning of di
outcome. [Previous: deployment](../10-Deployment/README.md) |
[Next: best practices](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->