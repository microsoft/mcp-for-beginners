# Migration eines November-Peers mit dem C# SDK

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Steuere dieselben unveränderten alten und neuen MCP-Peers wie in der
[Python-Lösung](../python/README.md) mit dem offiziellen C# SDK,
`ModelContextProtocol` 2.4.1 und weise anhand der Übertragung nach, welche Revision verwendet wurde. Lies
zuerst die [Lektionsübersicht](../../README.md) und die [C# Karte](../../cards/csharp.md)
durch.

Der Selbsttest beantwortet für C# dieselben Fragen wie die Python-Tests
für Python:

- Erreicht der Client 2026-07-28 ohne einen `initialize` Handshake?
- Fällt er nur dann auf 2025-11-25 zurück, wenn du es erlaubst?
- Schlägt ein stiller Downgrade mit einer deutlichen Fehlermeldung fehl?
- Werden „nicht unterstützt“ und „fehlgeschlagen“ auseinandergehalten?

## Voraussetzungen

- **.NET SDK 10.0.404.** Das Projekt zielt auf `net10.0`.
- **Python 3.10 oder neuer** auf deinem `PATH` als `python`vorhanden. CI verwendet 3.13.17. Die
  Peers verwenden nur die Python-Standardbibliothek, daher muss nichts
  mit pip installiert werden. Um einen anderen Interpreter zu verwenden, setze die `PYTHON` Umgebungsvariable,
  zum Beispiel auf `$env:PYTHON = "py"`.

Das einzige NuGet-Paket ist `ModelContextProtocol` 2.4.1. Nach `dotnet restore`,
benötigt der Selbsttest kein Netzwerk: Jeder Peer läuft auf deinem Rechner, und der HTTP-
Peer lauscht auf `127.0.0.1`.

## Inhalt dieses Ordners

| Datei | Aufgabe |
| --- | --- |
| `MigrationLab.csproj` | Konsolenanwendung. Behandelt Warnungen als Fehler. |
| `Program.cs` | Einstiegspunkt. Führt den Selbsttest aus. `--trace-dir <folder>` schreibt außerdem pro Szenario einen JSON-Lines-Trace. |
| `SelfTest.cs` | Die sieben Prüfungen. Gibt für jede `PASS` oder `FAIL` aus und beendet sich mit Code 1, falls eine Prüfung fehlschlägt. |
| `LabPolicy.cs` | Die Regeln des Labs auf Basis des SDK: `ProveRevision`, der `RequireModern` Trace-Guard, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`und ein kleiner `outputSchema` Prüfer. |
| `Wire.cs` | Die Aufzeichner und die Starter der Peers. |

Die Peers werden nicht kopiert. Der Selbsttest startet die unveränderten Peers in
[`../python`](../python/README.md) mit `python`, sodass jede Sprache mit
denselben Bytes kommuniziert:

| Peer | Verwendung |
| --- | --- |
| `auth_error_peer.py` | Der moderne Peer: ein strikter 2026-07-28-Server. Mit `WEATHER_TOKEN=let-me-in`, `get_forecast` funktioniert es. Ohne diese Option schlägt der Aufruf fehl mit `-32010`. `--guard-discover` verweigert auch die Probe. |
| `legacy_peer.py` | Ein unveränderter 2025-11-25-Server. `--discover-error` bestimmt, wie er antwortet `server/discover`. |
| `broken_peer.py` | Ein ausgefallener Peer, der nie auf (`--mode silent`) antwortet oder Nicht-JSON schreibt (`--mode garbage`). |
| `http_peer.py` | Ein unveränderter 2025-11-25-Streamable-HTTP-Server, der auf `server/discover` mit 400, 401 oder 403 antwortet. |

## Ausführen

Vom Stammverzeichnis des Repositorys aus:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Erwartete Ausgabe. Die erste Zeile zeigt den vollständigen Pfad auf deinem Rechner, und die
Zeiten variieren:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Der Lauf dauert etwa 10 Sekunden, hauptsächlich durch das Starten von Python-Prozessen. Jede Wartezeit
ist begrenzt: Stille Peers erhalten ein Probe-Timeout von 0,5 Sekunden, ausgefallene Peers schlagen
innerhalb von 6 Sekunden fehl, und jedes Szenario hat ein Zeitlimit von 30 Sekunden.

Um die Übertragungs-Traces zu behalten, gib einen Ordner an:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Jede Datei enthält ein JSON-Objekt pro Nachricht mit `seq`, `dir`
(`client->server` oder `server->client`), dem HTTP-Status für HTTP-Szenarien
und dem JSON-RPC- `message`. Die C# Traces werden nicht eingecheckt, weil jeder Lauf
dieselben Fakten überprüft. Lösche den Ordner, wenn du fertig bist.

## Wie die Übertragung aufgezeichnet wird

Das SDK protokolliert die Übertragung nicht selbst, daher zeichnet das Lab sie unterhalb des Clients auf:

- **stdio.** `RecordingClientTransport` umschließt `StdioClientTransport`. Es
  zeichnet jede `JsonRpcMessage` auf, die der Client sendet, sowie jede Nachricht, die das SDK
  zurückliest.
- **HTTP.** `RecordingHandler`, ein `DelegatingHandler` an dem `HttpClient` , den
  `HttpClientTransport` verwendet, zeichnet jeden Request-Body sowie Status
  und Body der Antwort auf.

`ProveRevision` bestimmt anschließend allein anhand dieser Nachrichten die Ära. Ein erfolgreicher
`initialize` belegt die alte Ära. Ein erfolgreicher `server/discover`, auf den ausschließlich
Requests folgen, die `io.modelcontextprotocol/protocolVersion` in `_meta`,
tragen, belegt die moderne Ära. Alles andere ist nicht nachgewiesen.

Der gekürzte moderne Trace. Kein `initialize` wird gesendet, und jeder Request
trägt die Version:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Der Fallback-Trace gegen `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Was jede Prüfung nachweist

Regeln in **Fettdruck** zitieren die Spezifikation. Mit *Praxis* markierte Zeilen sind technische
Entscheidungen dieses Labs, keine Anforderungen der Spezifikation.

| Prüfung | Nachweis | Regel |
| --- | --- | --- |
| 1. Moderner Peer, kein `initialize` | Wenn `ProtocolVersion` auf `null`belassen wird, handelt der Client 2026-07-28 mit `auth_error_peer.py`aus. Die Übertragung besteht genau aus `server/discover`, `tools/list`, `tools/call`. Jeder Request trägt die Version in `_meta`. `structuredContent` stimmt mit `outputSchema`überein, und `RequireModern` besteht die Prüfung. | Ein Client, der beide Ären unterstützt, **SOLLTE** vor jedem anderen Request mit `server/discover` eine Probe durchführen ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Alter Peer fällt zurück | `-32601`, `-32602`und `-32000` bei der Probe führen jeweils zu `initialize`. `NegotiatedProtocolVersion` ist `2025-11-25`, `get_forecast` funktioniert weiterhin, `ProveRevision` meldet die alte Ära, und `RequireModern` wirft `SilentDowngradeException`. Ein leeres `{}` Discover-Ergebnis wirft `JsonException` und sendet kein `initialize`. | Der Fallback **DARF NICHT** an einen bestimmten Fehlercode gebunden sein ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Festgelegter Client verweigert den Downgrade | Mit `ProtocolVersion = "2026-07-28"`wirft der Client `McpException` („does not support the requested protocol version '2026-07-28'“) nach der Probe und vor `initialize`. Die Übertragung enthält nur `server/discover`, und die Ära ist nicht nachgewiesen. | Ein rein moderner Client **SOLLTE** zuerst eine Probe durchführen, damit er deterministisch fehlschlägt und „dem Benutzer einen Fehler mit einer konkreten Handlungsmöglichkeit anzeigt“ ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Stille und nicht erreichbare Peers sind zeitlich begrenzt | Ein Peer, der auf die Probe nicht reagiert, erhält `notifications/cancelled` nach 0,5 Sekunden `DiscoverProbeTimeout`, dann `initialize`, und endet am 2025-11-25. Mit festgelegter Version schlägt derselbe Peer mit `McpException`fehl. Ein nicht erreichbarer Peer, der schweigt oder unleserliche Daten schreibt, schlägt mit `TimeoutException` innerhalb von 6 Sekunden fehl, und sein Trace bleibt unbestätigt. | Legacy-Server antworten mit „implementierungsdefinierten Fehlern (üblicherweise `-32601` oder `-32602`) oder überhaupt nicht“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Die 6-Sekunden-Grenze entspricht *der Praxis*. |
| 5. Die Authentifizierung wählt niemals eine Version aus | Über HTTP führen 401 und 403 bei der Probe zu einem Fehler `HttpRequestException`, und es wird nur `server/discover` gesendet. Bei einem leeren 400 wird auf 2025-11-25 zurückgegriffen, und ein Client mit festgelegter Version lehnt dies ab. Über stdio beantwortet das SDK eine `-32010` Probe, indem es `initialize`. `LabPolicy.ConnectAsync` Blöcke sendet, die `initialize` abfangen, bevor die Anfrage über die Leitung gesendet wird, und einem `-32601` Peer dennoch erlauben, auf eine andere Version zurückzugreifen. | Ein Client, der beide Versionen unterstützt, **DARF** zuerst eine moderne Anfrage senden und bei `400 Bad Request` dieser **SOLLTE** den Antworttext prüfen ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 und 403 stammen von der [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)und nicht von der Versionierung. Nach `-32010` nicht auf eine andere Version zurückzugreifen, ist *gängige Praxis*: und weicht bewusst vom Wortlaut der Spezifikation ab. |
| 6. Nicht unterstützt ist nicht fehlgeschlagen | Beim alten Peer ist `resources` nicht unterstützt, weil `ServerCapabilities.Resources` nicht enthalten ist `null`, und es wird kein `resources/list` gesendet. `get_alerts` ist nicht unterstützt, weil `tools/list` es nicht enthält, und es wird kein `tools/call` gesendet. Ein `get_forecast` Aufruf ohne Token schlägt mit `-32010`fehl, und der Client bleibt auf 2026-07-28, ohne `initialize`. | *Praxis.* Nicht unterstützt bedeutet, einen anderen Weg zu wählen. Fehlgeschlagen bedeutet, der Ursache nachzugehen. |
| 7. Negativfall für das Ausgabeschema | Mit `--bad-output`geben beide Peers `"temperature_c": "warm"` zurück und liefern kein `conditions`. `CallToolAsync` und gibt dieses Ergebnis in beiden Versionen ohne Fehler zurück. `TryToolAsync` prüft es anhand des `outputSchema` und meldet `failed`. | Server **MÜSSEN** strukturierte Ergebnisse zurückgeben, die dem Ausgabeschema entsprechen, und Clients **SOLLTEN** sie validieren ([Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Jede Prüfung schlägt aus dem richtigen Grund fehl. Als die Berechtigungsprüfung in
`RefusePermissionDowngrade` und die Schema-Prüfung deaktiviert waren, schlugen die Prüfungen 5 und 7
fehl, und der Lauf wurde mit Code 1 beendet:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Was SDK 2.4.1 tut

Diese Verhaltensweisen ergeben sich aus den obigen Läufen und aus
[`McpClientImpl.cs` in Version v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Der Selbsttest überprüft alle Verhaltensweisen. Eine SDK-Änderung, die sie verändert, lässt den
Lauf fehlschlagen.

- **Bei jedem JSON-RPC-Fehler während der Probe wird auf eine andere Version zurückgegriffen,** mit Ausnahme von `-32020`, `-32021`,
  und `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Dazu gehört auch `-32010`. Das SDK behandelt einen Berechtigungsfehler nicht als Sonderfall,
  weshalb das Labor `ConnectAsync`.
- **Bei HTTP 400 und 404 wird auf eine andere Version zurückgegriffen. Bei anderen Statuscodes nicht**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Ein 401 oder 403 wird als `HttpRequestException`gemeldet, weshalb das SDK über HTTP
  einen Berechtigungsfehler bereits nicht als Versionshinweis behandelt.
- **Bei einem Timeout der Probe wird auf eine andere Version zurückgegriffen**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Der Client sendet für die Probe außerdem `notifications/cancelled` .
- **Ein Client mit festgelegter Version führt die Probe trotzdem aus,** und löst dann einen Fehler aus `McpException` bevor
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Die Meldung besagt, der Server „scheint den Initialize-Handshake zu verlangen“,
  selbst wenn die Probe mit `-32010`abgelehnt wurde. Untersuche den Trace, um die
  tatsächliche Ursache zu finden.
- **Ein leeres Discover-Ergebnis ist kein Signal, auf eine andere Version zurückzugreifen.** `{}` löst einen Fehler aus
  `JsonException` weil erforderliche `DiscoverResult` Elemente fehlen. Die
  stdio-Tabelle der Lektion behandelt „ein Ergebnis, das kein `DiscoverResult`ist“ als
  Legacy-Version, und das Python-Labor greift auf eine andere Version zurück. Der C# Client schlägt stattdessen mit einer deutlichen Fehlermeldung fehl.
- **Der Client validiert nicht, was `structuredContent`.** `CallToolAsync`
  Inhalt zurückgibt, der gegen das `outputSchema` verstößt, ohne einen Fehler auszulösen. Validiere es
  selbst, wie es `TryToolAsync` tut.
- **Der stdio-Reader verwirft Zeilen, die kein JSON sind**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Ein Peer, der unleserliche Daten schreibt, sieht genauso aus wie ein schweigender Peer, und der Recorder
  kann diese Zeilen nicht sehen, weil er dem Parser vorgeschaltet ist.

`SchemaCheck` in `LabPolicy.cs` deckt nur die Schlüsselwörter ab, die in den Schemata des Labors verwendet werden:
`type`, `enum`, `required`, `properties`, `items`, und das `false` Schema. In der
Produktion solltest du einen vollständigen JSON-Schema-2020-12-Validator verwenden.

## NICHT VERIFIZIERT

Diese Fälle werden nicht getestet. Daher macht diese README dazu keine Aussagen, die über
die Angaben im SDK-Quellcode hinausgehen:

- **`-32022` bei einer gemeinsamen Version oder wenn es keine gemeinsame Version gibt.** Die eingefrorenen
  Peers unterstützen nur eine moderne Version und können daher den
  Wiederholungsversuch des SDK nicht auslösen
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` und `-32021` bei der Probe.** Kein eingefrorener Peer sendet diese Antworten. Der
  Quellcode wirft bei beiden erneut einen Fehler, ohne auf eine andere Version zurückzugreifen
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, Weiterleitungen und HTTP-Timeouts.** `http_peer.py` beantwortet nur
  400, 401 und 403.
- **Linux und macOS.** Der Selbsttest wurde nur unter Windows bestanden. CI führt ihn unter
  `ubuntu-24.04`aus, was für dieses Projekt bisher noch nicht beobachtet wurde.
- **Kaltstarts.** Die antwortenden Peers erhalten ein Zeitlimit von 10 Sekunden
  `DiscoverProbeTimeout`, wie die [C# Karte](../../cards/csharp.md) vorschlägt.
  Der Selbsttest wurde noch nicht auf einem ausgelasteten Build-Agent gemessen.
- **OAuth und `subscriptions/listen`.** Das Labor deckt keines von beiden ab.

Zurück zur [Lektionsübersicht](../../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->