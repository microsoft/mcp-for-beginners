# Dieselben Aufrufe auf zwei echten Replikaten ausführen

> Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Wahlmodul erweitert [Lab 10, Bereitstellungsstrategien](../README.md). Du startest
zwei MCP-Server als separate Betriebssystemprozesse, schaltest einen Round-Robin-Proxy
davor und gibst ihnen einen gemeinsamen Speicher. Dann bringst du einen der Server absichtlich zum Absturz und
prüfst, ob dein Aufrufer es bemerkt.

Stell dir eine Garderobe mit zwei Mitarbeitenden und einer gemeinsamen Kleiderstange vor. Deine Abholnummer befindet sich
an der Stange und nicht im Gedächtnis einer bestimmten Person, sodass jede der beiden Personen deinen
Mantel holen kann. Die Person prüft trotzdem, ob die Abholnummer zu dir gehört. Wenn eine Person
Pause macht, arbeitet die andere weiter mit derselben Kleiderstange.

Plane für den lokalen Teil 45–60 Minuten ein. Der Azure-Teil ist optional.

## Was du lernen wirst

- Warum ein Server mit der Spezifikation 2026-07-28 keine Sitzungshaffinität braucht und wodurch sie ersetzt wird.
- Wie ein vom Server ausgegebener Handle auf jedem Replikat an den Aufrufer gebunden bleibt, der ihn erstellt hat.

- Wie du sicher erneut versuchst, wenn ein Replikat nach dem Commit abstürzt: eine neue JSON-RPC-
  `id`, derselbe Schlüssel für die Anwendungsoperation und keine doppelte Nebenwirkung.
- Wie ein W3C-`traceparent` in `_meta` es ermöglicht, Spans von verschiedenen
  Replikaten zusammenzuführen.
- Wie du die Latenz bei kaltem und warmem Start, Aufrufe pro Replikat und Speicheroperationen
  misst und die Zählwerte anschließend in eine Kostenschätzung *umwandelst*.
- Warum ein langer `subscriptions/listen`-Stream und Zeitlimits für serverlose Ausführungen
  unterschiedliche Anforderungen mit sich bringen.

## Voraussetzungen

- Schließe [zustandslose Anfragen und explizite Handles](../../../03-GettingStarted/17-stateless-core/README.md) ab.
  In diesem Lab werden die In-Process-Replikate in echte Prozesse verschoben.
- Lies [Abonnements und Änderungsereignisse](../../../03-GettingStarted/19-subscriptions/README.md),
  um die spätere Vergleichstabelle in diesem Lab einordnen zu können.
- CPython 3.13.17 (das Kursziel) und `mcp==2.3.0`. Die unten aufgezeichneten Durchläufe
  verwendeten CPython 3.13.14 unter Windows.
- Für den lokalen Teil sind weder Docker noch ein Cloud-Konto, eine Modell-API oder Zugangsdaten erforderlich.

## Wie die Testumgebung aufgebaut ist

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

| Datei | Aufgabe |
| --- | --- |
| `server.py` | Ein Replikat. Zustandsloses Streamable HTTP `MCPServer` mit JSON-Antworten. Tools `create_basket`, `add_item` und `view_basket`. Ordnet ein Bearer-Token einem Prinzipal zu, fügt die Antwort-Header `x-replica` und `x-replica-pid` hinzu und stellt `/healthz` bereit. |
| `balancer.py` | Ein einfacher Round-Robin-Reverse-Proxy. Er bindet Aufrufer niemals an ein Replikat. Kann er keine Verbindung herstellen, versucht er es mit dem nächsten Replikat. Stürzt ein Replikat ab, nachdem die Anfrage gesendet wurde, gibt er `502` mit `x-upstream-error: after-send` zurück, weil er nicht wissen kann, ob das Tool den Commit ausgeführt hat. |
| `fleet.py` | Startet beide Replikate und den Load Balancer an temporären Loopback-Ports, wartet mit einer Frist auf `/healthz` und beendet oder startet ein Replikat neu. |
| `client.py` | Führt das Szenario aus, zeichnet auf, welches Replikat jede Anfrage bearbeitet hat, versucht Vorgänge sicher erneut und gibt die Messwerte aus. |
| `cost_estimate.py` | Wandelt gemessene Zählwerte in eine gekennzeichnete Kostenschätzung um. |
| `test_two_replicas.py` | Sieben Tests, die die Invarianten nachweisen. |
| `Dockerfile`, `../infra/` | Optionale Bereitstellung in Azure Container Apps. Von den Kursautoren nicht ausgeführt. |

Der Load Balancer ist ein separater Prozess und kein clientseitiger Round-Robin-Mechanismus. Eine
clientseitige Schleife könnte die Replikate selbst auswählen, aber dann wüsste dein Client
von den Replikaten, und genau das verbirgt ein echter Load Balancer. Mit einem Proxy
sieht der Client eine einzige URL, wie auch in Azure.

## Ausführen

Wechsle zum Stammverzeichnis des Repositorys:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Verwende unter macOS oder Linux `python3`, wenn `python` nicht in deinem Pfad liegt.

### Erwartete Ausgabe

Prozess-IDs, Ports, Trace-IDs und Zeitangaben unterscheiden sich bei jedem Durchlauf. Die Reihenfolge der Replikate
kann mit `B` beginnen. Die Ausgabe stammt aus einem aufgezeichneten Durchlauf:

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

Jede `[A#9:502 -> B#10:200]`-Spur listet für jeden Versuch das Replikat, das JSON-RPC-`id` und
den HTTP-Status auf. Der Windows-Exitcode für einen beendeten Prozess ist
`1`. Der Exitcode `70` stammt vom Test-Hook, der ein Replikat nach dem Commit
abstürzen lässt.

## Warum keine Sitzungshaffinität erforderlich ist

Die Spezifikation definiert MCP als zustandsloses Protokoll. Unter
[Zustandslosigkeit](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
heißt es, dass Server **NICHT** verlangen **SOLLTEN**, dass ein Client dieselbe Verbindung oder
denselben Prozess wiederverwendet, und dass ein anfrageübergreifender Zustand mit einer expliziten Kennung **MUSS**
referenziert werden, die der Client bei jeder Anfrage übermittelt. Der
[Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
hat Sitzungen auf Protokollebene entfernt, sodass es kein `Mcp-Session-Id` gibt, nach dem weitergeleitet werden könnte.

Damit bleiben zwei Aufgaben für deinen Code:

1. **Zustand außerhalb des Prozesses halten.** Beide Replikate öffnen dieselbe SQLite-Datei.
   Jeder Tool-Aufruf öffnet eine eigene kurze Transaktion, und Schreibvorgänge verwenden
   `BEGIN IMMEDIATE`, sodass die beiden Prozesse niemals Teile eines Schreibvorgangs ineinander verschachteln.
2. **Jede Verwendung eines Handles autorisieren.** `create_basket` gibt einen
   nicht vorhersagbaren `basket_id` zurück, und der Speicher zeichnet den Prinzipal auf, dem es gehört.
   `view_basket` und `add_item` suchen sowohl den Warenkorb *als auch* den Besitzer. bob
   erhält für den Warenkorb einer anderen Person dieselbe `Basket unavailable`-Antwort wie für einen
   nicht vorhandenen Warenkorb, sodass der Fehler nicht bestätigt, dass ein Handle
   tatsächlich existiert.

Da beide Aufgaben in Code und Daten verankert sind, bleibt die Azure-Container-Apps-Einstellung für
[Sitzungshaffinität](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
auf ihrem Standardwert `none`.

## Ein Replikat neu starten und den Zustand beibehalten

`fleet.kill("A")` beendet den Prozess von Replikat A. Der Verbindungsversuch des Load Balancers
schlägt fehl, daher sendet er die Anfrage an B, das den Warenkorb aus dem Speicher liest.
`fleet.restart("A")` startet einen neuen Prozess mit einer neuen Prozess-ID und einem neuen
Port, und der Load Balancer wird über die neue Adresse informiert. Das neu gestartete A bedient dann einen
Warenkorb, dessen Erstellung es nie miterlebt hat. Das ist die Eigenschaft, die horizontale Skalierung ermöglicht: Kein Replikat
besitzt irgendetwas.

## Erneut versuchen, ohne doppelte Nebenwirkungen auszulösen

Der gefährliche Fehlerfall ist ein Replikat, das den Commit ausführt und dann abstürzt, bevor es
antwortet. Der Test-Hook tut genau das beim Aufruf von `cheese`:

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

- **Für jeden Versuch eine neue JSON-RPC-`id`.** Die `id` ordnet eine Antwort
  lediglich ihrer Anfrage zu. Die Spezifikation verlangt, dass sie sich von jeder Anfrage unterscheidet,
  auf deren Antwort der Sender noch wartet, und sagt nichts darüber aus, ob die Arbeit
  bereits erledigt wurde. Das SDK weist jedem Versuch eine neue `id` zu, verwende also nicht
  die `id`, um doppelte Vorgänge zu erkennen.
- **Für dieselbe Absicht denselben Operationsschlüssel verwenden.** `add_item` und
  `create_basket` erfordern ein `operation_key`. Der Speicher sichert jeden Schlüssel pro
  Prinzipal mit einem Fingerabdruck der Argumente und dem Ergebnis in derselben
  Transaktion wie die Änderung. Bei einer Wiederholung mit denselben Argumenten wird das
  gespeicherte Ergebnis mit `replayed: true` zurückgegeben. Eine Wiederholung mit *anderen* Argumenten wird
  mit `Operation key already used for a different request` abgelehnt.

`client.py` versucht nur schreibgeschützte Tools oder Aufrufe mit einem Operationsschlüssel erneut.
Schlüssel und Warenkörbe laufen ab, sodass der Speicher begrenzt bleibt.

## Traces über Replikate hinweg korrelieren

Die Spezifikation reserviert die `traceparent`, `tracestate`, sowie `baggage` Schlüssel
im [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
für den W3C Trace Context. `client.py` sendet eine Trace-ID für die gesamte `cheese`
Operation und eine neue Span-ID für jeden Versuch:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Der Load Balancer protokolliert die weitergeleitete Trace-ID, und jedes Replikat schreibt eine JSON-
`tool_call` Protokollzeile mit `trace_id`, `parent_span_id`, `jsonrpc_id`und
`operation_key`. In der erwarteten Ausgabe protokollierte Replikat A den abgeschlossenen
Versuch und Replikat B die Wiederholung, beide unter der Trace-ID
`ba68082fee58d280957fa593d06a6a0d`. Suche nach dieser ID, um beide Spans zu finden.
Ein fehlerhaftes `traceparent` wird ignoriert, und das Replikat startet einen neuen Trace.

Dieses Labor schreibt Protokollzeilen, anstatt OpenTelemetry-Spans zu exportieren. Daher
kannst du sie ohne Collector lesen. Die Feldnamen stimmen mit denen überein, die ein
Exporter senden würde.

## Latenz, Aufrufe und Speichervorgänge messen

Die Latenztabelle enthält eine Zeile pro Replikat- *Prozess*, damit ein neu gestartetes Replikat
eine neue Zeile erhält:

- **Startzeit in ms**: vom Starten des Prozesses bis zu einem betriebsbereiten `/healthz`.
- **Kaltstart in ms**: die erste MCP-Anfrage, die dieser Prozess verarbeitet hat.
- **Warm p50 in ms**: der Median der übrigen Werte.
- **Anfragen** und **Speichervorgänge**: die vom Client, von jeder
  Replikat- `/stats` Route und den Protokollzeilen gezählt werden. Die Tests prüfen, ob alle
  drei übereinstimmen.

Dies sind Loopback-Messungen auf einem Rechner. Sie zeigen, wo Zeit anfällt,
zum Beispiel beim Starten des Interpreters, aber nicht die Cloud-Latenz. Die Tests prüfen
Invarianten, keine Zeitgrenzwerte: Beide Replikate haben Anfragen verarbeitet, und der Zustand ist erhalten geblieben.

## Kosten anhand deiner Messwerte schätzen

`cost_estimate.py` ist eine **Schätzung**, und als technische Praxis gekennzeichnet. Sie
ist keine Rechnung, Preisliste oder Protokollanforderung:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Der Kurs enthält keine Preise, da diese sich ändern und von Region und
Währung abhängen. Kopiere `prices.example.json` nach `prices.json`, trage die Einzelpreise
von den verlinkten Azure-Preisseiten ein und führe Folgendes aus:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Die Schätzung verwendet vCPU- und Speichergrößen, die `infra/main.bicep`entsprechen. Sie
zieht den monatlichen Gratis-Kontingent nicht ab, da dieser von allen
Apps in deinem Abonnement gemeinsam genutzt wird. Eine lineare Skalierung überschätzt die Rechenleistung bei einer stark ausgelasteten App und
unterschätzt sie, wenn `minReplicas` nicht ausgelastete Replikate weiterlaufen lässt. Vergleiche die Schätzung daher
mit tatsächlichen Zahlen, wenn du die App bereitstellst.

## Lang laufende Streams und Hosting-Beschränkungen

Kurze Tool-Aufrufe eignen sich für fast jeden Host. Ein `subscriptions/listen` Stream ist
etwas anderes: Es handelt sich um eine einzelne Anfrage, deren Antwort offen bleibt.

| Frage | `subscriptions/listen` (Protokoll) | Azure Container Apps | Azure Functions, HTTP-Trigger |
| --- | --- | --- | --- |
| Wie lange kann eine einzelne Anfrage dauern? | Keine protokollbedingte Höchstdauer. Der Stream bleibt offen, bis der Client ihn abbricht, der Server ihn beendet oder die Verbindung geschlossen wird. | Ingress- [Anfrage-Timeout beträgt 240 Sekunden](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium Ingress, das auf einem kostenpflichtigen dedizierten Workloadprofil ausgeführt wird, bietet ein [Inaktivitäts-Timeout für Anfragen von 4–30 Minuten](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (Standardwert: 4 Minuten). | Eine Funktion mit HTTP-Trigger muss innerhalb von [230 Sekunden](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) auf jedem Tarif antworten. Danach erhält der Aufrufer eine `502` während die Funktion weiterläuft. |
| Separates Ausführungslimit | Keines. | Keines pro Anfrage, abgesehen vom Ingress. Replikate laufen, bis sie herunterskaliert werden. | Funktions-Timeout: Consumption standardmäßig 5 Minuten, höchstens 10. Flex Consumption, Premium und Dedicated: standardmäßig 30 Minuten. |
| Was passiert, wenn der Stream unerwartet endet? | Die [Verbindung wird ohne Abschlussergebnis geschlossen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Der Client kann die Verbindung wiederherstellen, muss erneut `subscriptions/listen` senden und sollte den aktuellen Zustand abrufen, da verpasste Benachrichtigungen nicht erneut gesendet werden. | Dieselben Protokollregeln. Auch eine Herunterskalierung oder eine neue Revision kann offene Streams beenden. | Dieselben Protokollregeln, aber das passiert deutlich häufiger. |
| Eignung für dieses Labor | Nicht verwendet. Die Tools dieses Labors führen kurze Aufrufe aus. | Gut geeignet für kurze Aufrufe. Bei langen Streams benötigt der Client eine Funktion zum erneuten Verbinden und Abrufen des Zustands. | Kurze Aufrufe sind geeignet. Ein dauerhaft geöffneter Listen-Stream passt nicht zum HTTP-Limit. |

Hosting-Beschränkungen sind Plattformfakten. Ob häufige erneute Verbindungen akzeptabel sind, ist
technische Praxis und keine Protokollanforderung. Ob das 240-Sekunden-Limit von
Container Apps einen Stream unterbricht, der weiterhin Ereignisse sendet, wurde hier nicht überprüft.
Teste das in deiner eigenen Bereitstellung, bevor du dich darauf verlässt.

## Optional: Bereitstellung in Azure Container Apps mit begrenztem Budget

> [!IMPORTANT]
> **NICHT VERIFIZIERTE Bereitstellung.** Die Kursautoren haben
> `infra/main.bicep` mit Bicep CLI 0.49.2 kompiliert und Lint-Prüfungen ausgeführt, aber weder das Image erstellt noch es
> bereitgestellt. Bei den Schritten werden kostenpflichtige Ressourcen erstellt: eine Basic-
> Containerregistrierung, ein Speicherkonto, ein Log-Analytics-Arbeitsbereich und eine
> Container-App. Ein Budget löst Warnungen aus, stoppt aber keine Ausgaben, und Kostendaten
> können um 8–24 Stunden verzögert eintreffen. Entferne alle Ressourcen, wenn du fertig bist.

`infra/main.bicep` hält die Bereitstellung klein:

- `minReplicas: 0` standardmäßig, sodass die App [auf null skaliert](https://learn.microsoft.com/azure/container-apps/scale-app)
  wird und im Leerlauf keine nutzungsabhängigen Gebühren anfallen.
- `maxReplicas: 2`, dem Höchstwert, den das Template zulässt.
- Sitzungsaffinität `none`, Einzelrevisionsmodus und 0,25 vCPU mit 0,5 GiB pro
  Replikat.
- Ein tägliches Ingestion-Limit für Log Analytics und eine Aufbewahrungsdauer von 30 Tagen.
- Ein monatliches Budget mit Warnungen bei 50 % und 90 % der tatsächlichen Kosten sowie bei 100 % der
  prognostizierten Kosten.
- Das Image wird mit einer verwalteten Identität abgerufen, und zufällige Bearer-Tokens werden als
  Secret übergeben. Der Server verweigert den Start außerhalb des Loopbacks, wenn die öffentlichen Fixture-
  Tokens verwendet werden.

> [!WARNING]
> Das Template bindet die SQLite-Datei über eine Azure-Files-Freigabe ein. Das hält
> diese Übung überschaubar, aber SQLite über ein Netzwerkdateisystem ist
> nur bei geringer Parallelität sicher, wie in
> [den eigenen Richtlinien von SQLite](https://www.sqlite.org/useovernet.html)beschrieben. Für echten
> Datenverkehr solltest du denselben Speichervertrag in einer verwalteten Datenbank umsetzen.

Stelle die App mit PowerShell 7 und der Azure CLI bereit. `az acr build` erstellt das Image in
Azure, du brauchst also kein Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Das Skript gibt die MCP-URL aus und legt `TWO_REPLICAS_TOKEN` und
`TWO_REPLICAS_BOB_TOKEN` in deiner PowerShell-Sitzung fest, ohne sie auszugeben.

Um zwei warme Replikate zu messen, erhöhe die Mindestanzahl nur für die Dauer der Messung:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Um einen Kaltstart zu messen, warte, bis die App auf null herunterskaliert wurde. Das Herunterskalieren
erfolgt nach einer Abkühlphase. Prüfe daher mit
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
und führe den Client dann erneut aus. Seine erste Anfrage umfasst den Start des Replikats.

Die Namen der Replikate stammen aus der Umgebungsvariable `CONTAINER_APP_REPLICA_NAME` .
Speichervorgänge und Trace-Korrelation findest du in den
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

Miss die tatsächlichen Kosten im Azure-Portal: Öffne **Kostenverwaltung** > **Kosten
analyse**, lege den Umfang auf deine Ressourcengruppe fest, gruppiere nach **Messgröße**, und verwende eine
tägliche Granularität. Vergleiche die Werte mit deiner `cost_estimate.py` Ausgabe und passe
deine Annahmen an. Warte einen Tag, bis die Daten eingetroffen sind.

Entferne alle Ressourcen:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Der zweite Befehl gibt `false` aus, sobald der Löschvorgang abgeschlossen ist.

## Überprüfen

Führe die Tests aus von `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Erwartetes Ergebnis: `7 passed`. Jeder Test startet ein eigenes Replikatpaar, daher dauert die
Testsuite ein bis zwei Minuten. Füge `-s` hinzu, um die Latenztabelle anzuzeigen.

| Kriterium | Test |
| --- | --- |
| Aufrufe wechseln zwischen zwei Prozessen, und ein Handle eines Replikats funktioniert auf dem anderen ohne Sitzungsheader | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Ein anderer Prinzipal wird auf beiden Replikaten abgewiesen, und eine Anfrage ohne Token erhält `401` | `test_other_principal_is_denied_on_either_replica` |
| Beende das Replikat, das ein Handle erstellt hat, arbeite auf dem anderen weiter, starte es neu und lies denselben Zustand auf beiden aus; bob wird weiterhin abgewiesen | `test_recycling_a_replica_preserves_authorized_state` |
| Ein Absturz nach dem Commit wird mit einer neuen JSON-RPC-`id` und demselben Operationsschlüssel wiederholt, ohne doppeltes Element; die Wiederverwendung des Schlüssels mit anderen Argumenten wird abgelehnt | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Eine Trace-ID verknüpft den Load Balancer und beide Replikate; ein fehlerhaftes `traceparent` startet einen neuen Trace | `test_traceparent_correlates_spans_across_replicas` |
| Kalte und warme Latenz, Anfragen pro Replikat und Speichervorgänge werden gemessen, auf drei Arten gezählt und in eine gekennzeichnete Schätzung eingespeist | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Ein Replikat, das über Loopback hinaus gebunden ist, weist die öffentlichen Fixture-Token zurück | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Überprüfe dein Verständnis:

- Warum kann der Load Balancer bei einem Verbindungsfehler ein Failover durchführen, aber nicht, nachdem er
  die Anfrage gesendet hat?
- Was würde schiefgehen, wenn die Wiederholung denselben Operationsschlüssel verwendete, aber das
  Element änderte?
- Welche Zahlen in der Tabelle würden sich in Azure ändern, und welche würden
  gleich bleiben?

## Herkunft der Quellen

Spezifikation (2026-07-28):

- [Zustandslosigkeit](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  und [`_meta` Trace-Kontext](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnements und Abbruch](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python-SDK `mcp==2.3.0`
([Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()` und `streamable_http_app()` mit
  `stateless_http=True` und `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` überträgt das `_meta` des Clients, einschließlich
  `traceparent`: `src/mcp/server/mcpserver/context.py` und
  `src/mcp/server/context.py`.
- Eine neue JSON-RPC-`id` pro Anfrage: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Ein `502` des Load Balancers wird als `MCPError` mit dem Code `-32603` sichtbar:
  `src/mcp/client/streamable_http.py`.

Azure auf Microsoft Learn:

- [Ingress-Übersicht](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [Sitzungsaffinität](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
  und [Ingress-Einstellungen der Umgebung](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skalierungsregeln und Replikatlimits](https://learn.microsoft.com/azure/container-apps/scale-app),
  [Integritätsprüfungen](https://learn.microsoft.com/azure/container-apps/health-probes)
  und [Azure-Files-Speicherbereitstellungen](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Abrechnung und kostenloses Guthaben](https://learn.microsoft.com/azure/container-apps/billing)
  und [integrierte Umgebungsvariablen](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Zeitüberschreitungen von Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  und [Einschränkungen für HTTP-Trigger](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Budgets erstellen](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  und [Tageslimit für Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Preise: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/) und
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Die Kursautoren haben `infra/main.bicep` erstellt und gelintet (Bicep CLI 0.49.2,
keine Warnungen) und `infra/deploy.ps1` ohne Fehler geparst. Nicht verifiziert: eine
Bereitstellung der Vorlage, der Image-Build, die Ausführung des Bereitstellungsskripts,
SQLite-Sperren auf Azure Files, das Löschen des Budgets, die KQL-Abfragen, die tatsächlichen Kosten
und wie Container Apps oder Functions einen langen `subscriptions/listen`
-Stream behandeln.

## Wie geht es weiter?

Kehre zu [Lab 10, Bereitstellungsstrategien](../README.md) zurück oder lies
[Eine zustandslose MCP-Anwendung skalieren](../../../05-AdvancedTopics/mcp-scaling/README.md),
um Produktionsmuster kennenzulernen.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->