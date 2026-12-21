# Führen Sie denselben Aufruf auf zwei echten Replikaten aus

> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Wahlmodul baut auf [Labor 10, Bereitstellungsstrategien](../README.md). Sie starten
zwei MCP-Server als separate Betriebssystemprozesse, schalten einen Round-Robin-Proxy
davor und geben ihnen einen gemeinsamen Speicher. Dann legen Sie absichtlich einen der Server lahm und prüfen, ob Ihr Aufrufer etwas davon bemerkt.
auf die vorgesehene Weise

Stellen Sie sich eine Garderobe mit zwei Angestellten und einem gemeinsamen Kleiderständer vor. Ihre Nummer befindet sich
am Ständer und nicht im Gedächtnis eines Angestellten, sodass jeder der beiden Ihre
Jacke holen kann. Der Angestellte prüft trotzdem, ob die Nummer zu Ihnen gehört. Wenn einer der beiden
Pause macht, arbeitet der andere mit demselben Kleiderständer weiter.

Planen Sie für den lokalen Teil 45–60 Minuten ein. Der Azure-Teil ist optional.

## Das lernen Sie

- Warum ein Server nach dem Stand vom 2026-07-28 keine Sitzungshaftung benötigt und was sie ersetzt.
- Wie ein vom Server ausgegebener Handle auf jedem Replikat an den Aufrufer gebunden bleibt, der ihn erstellt hat.
  bei jedem Replikat.
- Wie Sie sicher erneut versuchen, wenn ein Replikat nach dem Commit ausfällt: eine neue JSON-RPC
  `id`, derselbe Schlüssel für den Anwendungsvorgang und keine doppelte Nebenwirkung.
- Wie sich ein W3C `traceparent` -Kontext `_meta` zum Verknüpfen von Spans aus verschiedenen
  Replikaten verwenden lässt.
- Wie sich Latenz bei kaltem und warmem Start, Aufrufe pro Replikat und Speicher
  vorgänge messen und die Zahlen anschließend in eine Kostenschätzung *umwandeln*.
- Warum ein langer `subscriptions/listen` Datenstrom und serverlose Zeitlimits in
  unterschiedliche Richtungen weisen.

## Voraussetzungen

- Schließen Sie [zustandslose Anfragen und explizite Handles](../../../03-GettingStarted/17-stateless-core/README.md).
  ab. In diesem Labor verlagern Sie die In-Process-Replikate in echte Prozesse.
- Lesen Sie [Abonnements und Änderungsereignisse](../../../03-GettingStarted/19-subscriptions/README.md)
  als Gegenüberstellung in der Tabelle weiter unten in diesem Labor.
- CPython 3.13.17 (ist die Zielversion des Kurses) und `mcp==2.3.0`. Die aufgezeichneten Durchläufe
  unten wurden mit CPython 3.13.14 unter Windows ausgeführt.
- Für den lokalen Teil benötigen Sie weder Docker noch ein Cloud-Konto, eine Modell-API oder Anmeldedaten.

## So greifen die Bestandteile zusammen

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Datei | Rolle |
| --- | --- |
| `server.py` | Ein Replikat. Zustandsloses Streamable HTTP `MCPServer` mit JSON-Antworten. Tools `create_basket`, `add_item`, und `view_basket`. Ordnet ein Bearer-Token einem Principal zu, ergänzt `x-replica` - und `x-replica-pid` -Antwortheader und stellt `/healthz`. |
| `balancer.py` | einen kleinen Round-Robin-Reverse-Proxy dar. Er bindet Aufrufer nie an ein Replikat. Kann er keine Verbindung herstellen, versucht er es mit dem nächsten Replikat. Stirbt ein Replikat, nachdem die Anfrage gesendet wurde, gibt er `502` mit `x-upstream-error: after-send`zurück, da er nicht wissen kann, ob das Tool den Commit ausgeführt hat. |
| `fleet.py` | Startet beide Replikate und den Load Balancer an temporären Loopback-Ports, wartet mit einer Frist auf `/healthz` und beendet oder startet ein Replikat neu. |
| `client.py` | Führt das Szenario aus, zeichnet auf, welches Replikat jede Anfrage bearbeitet hat, versucht es sicher erneut und gibt die Messwerte aus. |
| `cost_estimate.py` | Wandelt die gemessenen Werte in eine gekennzeichnete Kostenschätzung um. |
| `test_two_replicas.py` | Sieben Tests, die die Invarianten nachweisen. |
| `Dockerfile`, `../infra/` | Optionale Bereitstellung in Azure Container Apps. Von den Kursautoren nicht ausgeführt. |

Der Load Balancer ist ein eigener Prozess und kein Round-Robin-Verfahren auf Clientseite. Eine
Schleife auf Clientseite könnte die Replikate selbst auswählen, aber dann wüsste Ihr Client
von den Replikaten – genau das, was ein echter Load Balancer verbirgt. Mit einem Proxy
sieht der Client nur eine URL, wie auch in Azure.

## Ausführen

Führen Sie im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Verwenden Sie unter macOS oder Linux `python3` , falls `python` nicht in Ihrem PATH liegt.

### Erwartete Ausgabe

Prozess-IDs, Ports, Trace-IDs und Zeitmessungen unterscheiden sich bei jedem Durchlauf. Die Reihenfolge der Replikate
kann mit `B`beginnen. Dies stammt aus einem aufgezeichneten Durchlauf:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Jeder `[A#9:502 -> B#10:200]` Verlauf listet für jeden Versuch das Replikat, die JSON-RPC `id`-ID und
den HTTP-Status auf. Der Windows-Exitcode für einen beendeten Prozess lautet
`1`. Der Exitcode `70` stammt aus dem Test-Hook, der ein Replikat zum Absturz bringt, nachdem es
den Commit ausgeführt hat.

## Warum keine Sitzungshaftung erforderlich ist

Die Spezifikation definiert MCP als zustandsloses Protokoll. Bei
[Zustandslosigkeit](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
SOLLTEN **Server** NICHT verlangen
dass ein Client dieselbe Verbindung oder denselben **Prozess wiederverwendet, und Zustände, die Anfragen überdauern,** MÜSSEN
über einen expliziten Bezeichner referenziert werden, den der Client bei jeder Anfrage übermittelt. Der
[Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
hat protokollseitige Sitzungen entfernt; es gibt daher keine `Mcp-Session-Id` Sitzung, anhand derer geroutet werden müsste.

Damit bleiben zwei Aufgaben für Ihren Code:

1. **Zustand außerhalb des Prozesses speichern.** Beide Replikate öffnen dieselbe SQLite-Datei.
   Jeder Tool-Aufruf öffnet eine eigene kurze Transaktion, und Schreibvorgänge verwenden
   `BEGIN IMMEDIATE`, sodass die beiden Prozesse niemals Teile eines Schreibvorgangs ineinander verschachteln.
2. **Jede Verwendung eines Handles autorisieren.** `create_basket` gibt einen
   nicht vorhersagbaren `basket_id`zurück, und der Speicher erfasst den Principal, dem
   er gehört. `view_basket` und `add_item` schlagen den Warenkorb *sowie* den Eigentümer nach. bob
   erhält dieselbe `Basket unavailable` Antwort für den Warenkorb einer anderen Person wie für einen
   Warenkorb, der nicht existiert. So bestätigt die Fehlermeldung nicht, dass ein Handle
   tatsächlich existiert.

Da beide Aufgaben in Code und Daten umgesetzt sind, bleibt die Einstellung für Sitzungshaftung in Azure Container Apps
[Sitzungshaftung](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
auf ihrem Standardwert `none`.

## Ein Replikat neu starten und den Zustand beibehalten

`fleet.kill("A")` beendet den Prozess von Replikat A. Der Verbindungsversuch des Load Balancers
schlägt fehl, also sendet er die Anfrage an B, das den Warenkorb aus dem Speicher liest.
`fleet.restart("A")` startet einen neuen Prozess mit einer neuen Prozess-ID und einem neuen
Port, und der Load Balancer erhält die neue Adresse. Das neu gestartete A bearbeitet dann einen
Warenkorb, dessen Erstellung es nie mitbekommen hat. Das ist die Eigenschaft der horizontalen Skalierung: Kein Replikat
besitzt irgendetwas.

## Erneut versuchen, ohne doppelte Nebenwirkungen

Der gefährliche Fehlerfall ist ein Replikat, das den Commit ausführt und dann stirbt, bevor es
antwortet. Der Test-Hook tut genau das beim `cheese` Aufruf:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Zwei Regeln machen den erneuten Versuch sicher:

- **Eine neue JSON-RPC `id` für jeden Versuch.** Die `id` ordnet eine Antwort lediglich einer
  Anfrage zu. Die Spezifikation verlangt, dass sie sich von allen Anfragen unterscheidet, auf die der Absender noch wartet, und sagt nichts darüber aus, ob die Arbeit
  bereits erledigt wurde. Das SDK erzeugt für jeden Versuch eine neue
  ID `id` ; verwenden Sie daher nicht
  die `id` zur Erkennung doppelter Aufrufe.
- **Derselbe Vorgangsschlüssel für dieselbe Absicht.** `add_item` und
  `create_basket` verlangen Sie einen `operation_key`. Der Speicher legt jeden Schlüssel pro
  Principal zusammen mit einem Fingerabdruck der Argumente und dem Ergebnis in derselben
  Transaktion wie die Änderung ab. Bei einer Wiederholung mit denselben Argumenten wird das
  gespeicherte Ergebnis mit `replayed: true`zurückgegeben. Eine Wiederholung mit *anderen* Argumenten wird
  mit `Operation key already used for a different request`.

`client.py` abgelehnt. Erneute Versuche führt er nur für schreibgeschützte Tools oder Aufrufe mit einem Vorgangsschlüssel durch.
Schlüssel und Warenkörbe laufen ab, sodass der Speicher eine begrenzte Größe behält.

## Traces über Replikate hinweg korrelieren

Die Spezifikation reserviert den `traceparent`, `tracestate`-Header und die `baggage` -Header
in [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
für W3C Trace Context. `client.py` sendet für den gesamten `cheese`
Vorgang eine Trace-ID und für jeden Versuch eine neue Span-ID:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Der Load Balancer protokolliert die weitergeleitete Trace-ID, und jedes Replikat schreibt eine JSON
`tool_call` -Protokollzeile mit `trace_id`, `parent_span_id`, `jsonrpc_id`, und
`operation_key`. In der erwarteten Ausgabe protokollierte Replikat A den Versuch mit Commit
und Replikat B die Wiederholung – beide unter der Trace-ID
`ba68082fee58d280957fa593d06a6a0d`. Suchen Sie nach dieser ID, um beide Spans zu finden.
Ein fehlerhaft formatierter `traceparent` wird ignoriert, und das Replikat beginnt einen neuen Trace.

Dieses Labor schreibt Protokollzeilen, statt OpenTelemetry-Spans zu exportieren, sodass Sie sie
ohne Collector lesen können. Die Feldnamen entsprechen denen, die ein
Exporter senden würde.

## Latenz, Aufrufe und Speichervorgänge messen

Die Latenztabelle enthält eine Zeile pro Replikat *prozess*, , sodass ein neu gestartetes Replikat
eine neue Zeile erhält:

- **Startzeit in ms**: vom Starten des Prozesses bis zu einem erfolgreichen `/healthz`.
- **Kaltstart in ms**: der ersten MCP-Anfrage, die dieser Prozess bearbeitet hat.
- **Warmstart, p50 in ms**: der Median der übrigen Werte.
- **Anfragen** und **Speichervorgänge**: werden vom Client, von jedem
  Replikat-Endpunkt `/stats` und anhand der Protokollzeilen gezählt. Die Tests prüfen, ob alle
  drei übereinstimmen.

Dies sind Loopback-Messungen auf einem einzelnen Computer. Sie zeigen, wo Zeit anfällt,
etwa beim Starten des Interpreters, sind aber keine Cloud-Latenzwerte. Die Tests prüfen
Invarianten, keine Zeitgrenzwerte: Beide Replikate haben Anfragen bearbeitet, und der Zustand blieb erhalten.

## Kosten anhand Ihrer Messwerte schätzen

`cost_estimate.py` ist eine **Schätzung**, , die als technische Praxis gekennzeichnet ist. Sie
ist weder eine Rechnung noch eine Preisliste oder eine Protokollanforderung:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Der Kurs enthält keine Preise, da diese sich ändern und von der Region und
Währung abhängen. Kopieren Sie `prices.example.json` nach `prices.json`, tragen Sie die Einheitspreise von den verlinkten Azure-Preisseiten ein und führen Sie Folgendes aus:
Die Schätzung verwendet vCPU- und Arbeitsspeichergrößen, die

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

entsprechen. Sie `infra/main.bicep`zieht
den monatlichen kostenlosen Freibetrag nicht ab, denn dieser wird von jeder
App in Ihrem Abonnement gemeinsam genutzt. Eine lineare Skalierung überschätzt die Rechenkosten bei einer ausgelasteten App und
unterschätzt sie, wenn `minReplicas` inaktive Replikate weiterlaufen lässt. Vergleichen Sie die Schätzung daher
bei einer Bereitstellung mit echten Zahlen.

## Lang laufende Datenströme und Hosting-Limits

Kurze Tool-Aufrufe passen auf fast jede Hosting-Plattform. Ein `subscriptions/listen` Datenstrom ist
etwas anderes: eine einzelne Anfrage, deren Antwortverbindung offen bleibt.

| Frage | `subscriptions/listen` (Protokoll) | Azure Container Apps | Azure Functions, HTTP-Trigger |
| --- | --- | --- | --- |
| Wie lange kann eine Anfrage dauern? | Keine protokollseitige Höchstdauer. Der Datenstrom bleibt offen, bis der Client abbricht, der Server ihn beendet oder der Transport geschlossen wird. | Das Ingress [-Anfragezeitlimit beträgt 240 Sekunden](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium Ingress, das auf einem kostenpflichtigen dedizierten Workloadprofil ausgeführt wird, bietet zusätzlich ein [Leerlaufzeitlimit für Anfragen von 4–30 Minuten](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) ((Standardwert: 4 Minuten).). | Eine Funktion mit HTTP-Trigger muss innerhalb von [230 Sekunden](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) antworten – bei jedem Tarif. Danach erhält der Aufrufer `502` einen Timeout, während die Funktion weiterläuft. |
| Separates Ausführungslimit | Keines. | Keines pro Anfrage, abgesehen vom Ingress. Replikate laufen, bis sie herunterskaliert werden. | Funktionszeitlimit: Im Tarif „Consumption“ standardmäßig 5 Minuten, maximal 10. Bei Flex Consumption, Premium und Dedicated standardmäßig 30 Minuten. |
| Was geschieht, wenn der Datenstrom unerwartet endet? | Der [Transport wird ohne Abschlussergebnis geschlossen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Der Client kann die Verbindung wiederherstellen, muss `subscriptions/listen` erneut senden und sollte den aktuellen Zustand abrufen, da verpasste Benachrichtigungen nicht erneut übertragen werden. | Dieselben Protokollregeln. Auch ein Herunterskalieren oder eine neue Revision kann offene Datenströme beenden. | Dieselben Protokollregeln; das passiert jedoch deutlich häufiger. |
| Eignung für dieses Labor | Nicht verwendet. Die Tools in diesem Labor führen kurze Aufrufe aus. | Gut für kurze Aufrufe geeignet. Bei langen Datenströmen benötigt der Client eine Logik zum Wiederverbinden und erneuten Abrufen. | Kurze Aufrufe sind geeignet. Ein lang laufender Ereignisstream passt nicht in das HTTP-Limit. |

Hosting-Limits sind Plattformgegebenheiten. Ob häufige Wiederverbindungen akzeptabel sind, ist
eine Frage der technischen Praxis und keine Protokollanforderung. Ob das 240-Sekunden-Limit von
Container Apps einen Datenstrom unterbricht, der fortlaufend Ereignisse sendet, wurde hier nicht überprüft.
Testen Sie dies in Ihrer eigenen Bereitstellung, bevor Sie sich darauf verlassen.

## Optional: Bereitstellung in Azure Container Apps mit begrenztem Budget

> [!IMPORTANT]
> **NICHT VERIFIZIERTE Bereitstellung.** Die Kursautoren haben
> `infra/main.bicep` mit Bicep CLI 0.49.2 kompiliert und die Lint-Prüfung ausgeführt, aber das Image nicht erstellt oder
> stellen Sie es bereit. Bei den folgenden Schritten werden kostenpflichtige Ressourcen erstellt: eine Basic
> Containerregistrierung, ein Speicherkonto, ein Log Analytics-Arbeitsbereich und eine
> Container-App. Ein Budget sendet Warnmeldungen, stoppt aber keine Ausgaben, und Kostendaten
> können sich um 8–24 Stunden verzögern. Löschen Sie nach Abschluss alle Ressourcen.

`infra/main.bicep` hält die Bereitstellung klein:

- `minReplicas: 0` standardmäßig, sodass die App [auf null skaliert](https://learn.microsoft.com/azure/container-apps/scale-app)
  und im Leerlauf keine nutzungsabhängigen Kosten verursacht.
- `maxReplicas: 2`, das vom Template zugelassene Maximum.
- Sitzungsaffinität `none`, Einzelrevisionsmodus und 0,25 vCPU mit 0,5 GiB pro
  Replikat.
- Eine tägliche Erfassungsgrenze für Log Analytics und eine Aufbewahrungsdauer von 30 Tagen.
- Ein monatliches Budget mit Warnmeldungen bei 50 % und 90 % der tatsächlichen Kosten sowie bei 100 % der
  prognostizierten Kosten.
- Das Image wird mit einer verwalteten Identität abgerufen, und zufällige Bearer-Tokens werden als
  Secret übergeben. Der Server verweigert den Start außerhalb von Loopback mit den öffentlichen Fixture-
  Tokens.

> [!WARNING]
> Das Template bindet die SQLite-Datei aus einer Azure Files-Freigabe ein. Dadurch beschränkt sich
> diese Übung auf eine bewegliche Komponente, aber SQLite über ein Netzwerkdateisystem ist
> nur bei geringer Parallelität sicher, gemäß
> [den eigenen Empfehlungen von SQLite](https://www.sqlite.org/useovernet.html). Für echten
> Datenverkehr sollten Sie denselben Speichervertrag in einer verwalteten Datenbank bereitstellen.

Stellen Sie die Anwendung mit PowerShell 7 und der Azure CLI bereit. `az acr build` erstellt das Image in
Azure, sodass Sie Docker nicht benötigen:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Das Skript gibt die MCP-URL aus und setzt `TWO_REPLICAS_TOKEN` und
`TWO_REPLICAS_BOB_TOKEN` in Ihrer PowerShell-Sitzung, ohne sie auszugeben.

Um zwei laufende Replikate zu messen, erhöhen Sie die Mindestanzahl nur während der Messung:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Um einen Kaltstart zu messen, warten Sie, bis die App auf null skaliert wurde. Das Herunterskalieren
erfolgt nach einer Abkühlzeit. Prüfen Sie daher mit
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Führen Sie dann den Client erneut aus. Seine erste Anfrage umfasst den Start des Replikats.

Die Namen der Replikate stammen aus der `CONTAINER_APP_REPLICA_NAME` Umgebungsvariablen.
Speichervorgänge und Trace-Korrelation stammen aus
[Konsolenprotokollen in Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Messen Sie die tatsächlichen Kosten im Azure-Portal: Öffnen Sie **Kostenverwaltung** > **Kosten
analyse**, Legen Sie den Umfang auf Ihre Ressourcengruppe fest, gruppieren Sie nach **Messgröße**, und verwenden Sie
eine tägliche Granularität. Vergleichen Sie das Ergebnis mit Ihrer `cost_estimate.py` Ausgabe und passen Sie
Ihre Annahmen an. Warten Sie einen Tag, bis die Daten vorliegen.

Löschen Sie anschließend alle Ressourcen:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Der zweite Befehl gibt `false` aus, sobald der Löschvorgang abgeschlossen ist.

## Überprüfen

Führen Sie die Tests über `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Erwartetes Ergebnis: `7 passed`. Jeder Test startet ein eigenes Paar von Replikaten, daher dauert die
Testsuite ein bis zwei Minuten. Fügen Sie `-s` hinzu, um die Latenztabelle anzuzeigen.

| Kriterium | Test |
| --- | --- |
| Aufrufe wechseln zwischen zwei Prozessen, und ein Handle von einem Replikat funktioniert auch auf dem anderen ohne Sitzungsheader | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Ein anderer Principal wird auf beiden Replikaten abgewiesen, und eine Anfrage ohne Token erhält `401` | `test_other_principal_is_denied_on_either_replica` |
| Beenden Sie das Replikat, das ein Handle erstellt hat, arbeiten Sie auf dem anderen weiter, starten Sie es neu und lesen Sie denselben Zustand auf beiden aus; bob wird weiterhin abgewiesen | `test_recycling_a_replica_preserves_authorized_state` |
| Ein Absturz nach dem Commit wird mit einer neuen JSON-RPC-Anfrage wiederholt `id` und demselben Vorgangsschlüssel, ohne doppelten Eintrag; die Wiederverwendung des Schlüssels mit anderen Argumenten wird abgewiesen | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Eine Trace-ID verknüpft den Load Balancer und beide Replikate; eine fehlerhafte `traceparent` startet einen neuen Trace | `test_traceparent_correlates_spans_across_replicas` |
| Kalt- und Warmlatenz, Anfragen pro Replikat und Speichervorgänge werden gemessen, auf drei Arten gezählt und in eine gekennzeichnete Schätzung eingespeist | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Ein Replikat, das an eine Adresse außerhalb von Loopback gebunden ist, weist die öffentlichen Fixture-Tokens zurück | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Überprüfen Sie Ihr Verständnis:

- Warum kann der Load Balancer bei einem Verbindungsfehler ein Failover durchführen, aber nicht, nachdem er die Anfrage
  gesendet hat?
- Was würde schiefgehen, wenn der Wiederholungsversuch denselben Vorgangsschlüssel, aber einen anderen
  Eintrag verwenden würde?
- Welche Zahlen in der Tabelle würden sich in Azure ändern, und welche blieben
  gleich?

## Quellen und Herkunft

Spezifikation (2026-07-28):

- [Zustandslosigkeit](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  und [`_meta` Trace-Kontext](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnements und Abbruch](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python-SDK `mcp==2.3.0`
([Version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, sowie `streamable_http_app()` mit
  `stateless_http=True` und `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` überträgt den vom Client gesendeten `_meta`, einschließlich
  `traceparent`: `src/mcp/server/mcpserver/context.py` und
  `src/mcp/server/context.py`.
- Eine neue JSON-RPC-Anfrage `id` pro Anfrage: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Ein `502` vom Load Balancer wird als `MCPError` mit dem Code `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, in Microsoft Learn:

- [Übersicht über den Ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [Sitzungsaffinität](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  und [Ingress-Einstellungen der Umgebung](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skalierungsregeln und Replikatgrenzen](https://learn.microsoft.com/azure/container-apps/scale-app),
  [Integritätsprüfungen](https://learn.microsoft.com/azure/container-apps/health-probes),
  und [Azure-Files-Speicherbereitstellungen](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Abrechnung und kostenloses Kontingent](https://learn.microsoft.com/azure/container-apps/billing)
  und [integrierte Umgebungsvariablen](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Zeitüberschreitungen von Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  und [Grenzwerte für HTTP-Trigger](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Budgets erstellen](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  und [tägliche Erfassungsgrenze für Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Preise: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), und
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Die Kursautoren haben den Code mit `infra/main.bicep` (Bicep CLI 0.49.2 zusammengestellt und geprüft,
ohne Warnungen) und fehlerfrei geparst. Nicht überprüft wurden: eine `infra/deploy.ps1` Bereitstellung des Templates, die Image-Erstellung, ein Durchlauf des Bereitstellungsskripts,
SQLite-Sperren auf Azure Files, das Löschen des Budgets, die KQL-Abfragen, die tatsächlichen Kosten
und das Verhalten von Container Apps oder Functions bei einem langen
Datenstrom. `subscriptions/listen`
Datenstrom.

## Wie geht es weiter?

Kehren Sie zurück zu [Lab 10: Bereitstellungsstrategien](../README.md), oder lesen Sie
[Eine zustandslose MCP-Anwendung skalieren](../../../05-AdvancedTopics/mcp-scaling/README.md)
für Produktionsmuster.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->