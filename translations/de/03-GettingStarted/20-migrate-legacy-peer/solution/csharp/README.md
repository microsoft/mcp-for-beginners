# Migrieren eines November-Peers mit dem C# SDK

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe dieselben eingefrorenen alten und neuen MCP-Peers aus wie in der
[Python-Lösung](../python/README.md) mit dem offiziellen C# SDK,
`ModelContextProtocol` 2.4.1, und weise anhand der übertragenen Daten nach, welche Version ausgeführt wurde. Lies zuerst
die [Lektionsübersicht](../../README.md) und die [C# Karte](../../cards/csharp.md)
.

Der Selbsttest beantwortet für C dieselben Fragen# wie die Python-Tests
für Python:

- Erreicht der Client 2026-07-28 ohne einen `initialize` Handshake?
- Fällt er nur dann auf 2025-11-25 zurück, wenn du es erlaubst?
- Wird ein stiller Downgrade deutlich gemeldet?
- Werden „nicht unterstützt“ und „fehlgeschlagen“ auseinandergehalten?

## Voraussetzungen

- **..NET SDK 10.0.404.** Das Projekt zielt auf `net10.0`.
- **Python 3.10 oder neuer** auf deinem `PATH` als `python`. CI verwendet 3.13.17. Die
  Peers verwenden nur die Python-Standardbibliothek; du musst also nichts
  mit pip installieren. Um einen anderen Interpreter zu verwenden, setze die `PYTHON` Umgebungsvariable,
  zum Beispiel `$env:PYTHON = "py"`.

Das einzige NuGet-Paket ist `ModelContextProtocol` 2.4.1. Danach `dotnet restore`,
benötigt der Selbsttest kein Netzwerk: Jeder Peer läuft auf deinem Rechner, und der HTTP
Peer lauscht auf `127.0.0.1`.

## Inhalt dieses Ordners

| Datei | Funktion |
| --- | --- |
| `MigrationLab.csproj` | Konsolen-App. Behandelt Warnungen als Fehler. |
| `Program.cs` | Einstiegspunkt. Führt den Selbsttest aus. `--trace-dir <folder>` schreibt außerdem für jedes Szenario eine JSON-Lines-Trace-Datei. |
| `SelfTest.cs` | Die sieben Prüfungen. Gibt für jede `PASS` oder `FAIL` aus und beendet sich mit Code 1, wenn eine Prüfung fehlschlägt. |
| `LabPolicy.cs` | Die Regeln des Labs auf Basis des SDK: `ProveRevision`, die `RequireModern` Trace-Prüfung, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`und ein kleiner `outputSchema` Prüfer. |
| `Wire.cs` | Die Aufzeichner und die Peer-Starter. |

Die Peers werden nicht kopiert. Der Selbsttest startet die eingefrorenen Peers in
[`../python`](../python/README.md) mit `python`, sodass jede Sprache mit
denselben Bytes kommuniziert:

| Peer | Verwendung |
| --- | --- |
| `auth_error_peer.py` | Der moderne Peer: ein strikter 2026-07-28-Server. Mit `WEATHER_TOKEN=let-me-in`, `get_forecast` funktioniert es. Ohne das scheitert der Aufruf mit `-32010`. `--guard-discover` weist die Probe ebenfalls zurück. |
| `legacy_peer.py` | Ein eingefrorener 2025-11-25-Server. `--discover-error` entscheidet, wie er antwortet `server/discover`. |
| `broken_peer.py` | Ein toter Peer, der nie antwortet (`--mode silent`) oder Nicht-JSON schreibt (`--mode garbage`). |
| `http_peer.py` | Ein eingefrorener 2025-11-25-Streamable-HTTP-Server, der mit `server/discover` 400, 401 oder 403 antwortet. |

## Ausführen

Im Stammverzeichnis des Repositorys:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Erwartete Ausgabe. Die erste Zeile zeigt den vollständigen Pfad auf deinem Rechner; die
Zeiten können variieren:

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

Die Ausführung dauert etwa 10 Sekunden, hauptsächlich wegen des Starts der Python-Prozesse. Jede Wartezeit
ist begrenzt: Stille Peers erhalten eine Probe-Timeout-Zeit von 0,5 Sekunden, tote Peers schlagen
innerhalb von 6 Sekunden fehl, und jedes Szenario hat eine Frist von 30 Sekunden.

Um die Übertragungs-Traces zu behalten, gib einen Ordner an:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Jede Datei enthält ein JSON-Objekt pro Nachricht, mit `seq`, `dir`
(`client->server` oder `server->client`), dem HTTP-Status für HTTP-Szenarien,
und dem JSON-RPC `message`. Die C# Traces werden nicht eingecheckt, da jeder Durchlauf
dieselben Fakten überprüft. Lösche den Ordner, wenn du fertig bist.

## Aufzeichnung der übertragenen Daten

Das SDK protokolliert die übertragenen Daten nicht für dich, also zeichnet das Lab sie unterhalb des Clients auf:

- **stdio.** `RecordingClientTransport` umschließt `StdioClientTransport`. Es
  zeichnet jede `JsonRpcMessage` Nachricht auf, die der Client sendet, sowie jede Nachricht, die das SDK
  zurückliest.
- **HTTP.** `RecordingHandler`, ein `DelegatingHandler` auf dem `HttpClient` verwendet, zeichnet jeden Anfrage-Body und den Antwort-
  `HttpClientTransport` status und -Body auf.
  entscheidet anschließend allein anhand dieser Nachrichten, aus welcher Ära die Verbindung stammt. Ein erfolgreicher

`ProveRevision` weist Legacy nach. Ein erfolgreicher
`initialize` , gefolgt ausschließlich von `server/discover`Anfragen, die
in `io.modelcontextprotocol/protocolVersion` enthalten, `_meta`,
weist Modern nach. Alles andere ist nicht nachgewiesen.

Die moderne Trace, gekürzt. Es wird kein `initialize` gesendet, und jede Anfrage
enthält die Version:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Die Fallback-Trace mit `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Was jede Prüfung nachweist

Regeln in **Fettdruck** zitieren die Spezifikation. Mit *Praxis* markierte Zeilen sind technische Entscheidungen
dieses Labs und keine Anforderungen der Spezifikation.

| Prüfung | Nachweis | Regel |
| --- | --- | --- |
| 1. Moderner Peer, kein `initialize` | Mit `ProtocolVersion` weggelassen, handelt der Client 2026-07-28 mit `null`aus. Die Übertragung ist genau `auth_error_peer.py`. Jede Anfrage enthält die Version in `server/discover`, `tools/list`, `tools/call`. Der Abgleich entspricht der `_meta`. `structuredContent` , und `outputSchema`ist erfolgreich. `RequireModern` Ein Client, der beide Ären unterstützt, | SOLLTE **mit** prüfen, bevor er eine andere Anfrage sendet `server/discover` stdio ([2. Alter Peer führt zum Fallback](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , und | `-32601`, `-32602`bei der Probe führen jeweils zu `-32000` . `initialize`. `NegotiatedProtocolVersion` funktioniert weiterhin, `2025-11-25`, `get_forecast` meldet Legacy und `ProveRevision` löst `RequireModern` aus. Ein leeres `SilentDowngradeException`Suchergebnis löst `{}` aus und sendet kein `JsonException` Der Fallback `initialize`. | DARF NICHT **an einen bestimmten Fehlercode gebunden sein** stdio ([3. Festgelegter Client weist den Downgrade zurück](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Mit | ausgelassen, löst der Client nach der Probe und vor `ProtocolVersion = "2026-07-28"`den Fehler `McpException` („unterstützt die angeforderte Protokollversion '2026-07-28' nicht“) aus. Die Übertragung enthält nur `initialize`, und der Nachweis ist nicht erbracht. `server/discover`Ein Client, der nur die moderne Version unterstützt, | SOLLTE **zuerst prüfen, damit er deterministisch fehlschlägt und dem Benutzer „einen umsetzbaren Fehler anzeigt“** Versionierung ([4. Stille und tote Peers sind zeitlich begrenzt](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| Ein Peer, der die Probe ignoriert, erhält nach dem 0,5-Sekunden- | Timeout `notifications/cancelled` , dann `DiscoverProbeTimeout`, und endet bei 2025-11-25. Mit festgelegter Version schlägt derselbe Peer mit `initialize`fehl. Ein toter Peer, der stumm bleibt oder fehlerhafte Daten schreibt, schlägt mit `McpException`innerhalb von 6 Sekunden fehl; seine Trace bleibt ohne Nachweis. `TimeoutException` Legacy-Server antworten mit „implementierungsdefinierten Fehlern, | üblicherweise (oder `-32601` oder gar nicht“ `-32602`) stdio ([. Die Begrenzung auf 6 Sekunden ist](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))Praxis *5. Die Authentifizierung bestimmt keine Ära*. |
| Über HTTP lösen 401 und 403 bei der Probe | aus, und es wird nur `HttpRequestException`gesendet. Ein leeres 400 führt zum Fallback auf 2025-11-25, und ein festgelegter Client weist es zurück. Über stdio beantwortet das SDK eine `server/discover` Probe, indem es `-32010` sendet. Das verhindert, dass sie `initialize`. `LabPolicy.ConnectAsync` übertragen wird, und ermöglicht weiterhin, dass ein `initialize` Peer zurückfällt. `-32601` Ein Client, der beide Ären unterstützt, | DARF **zuerst eine moderne Anfrage versuchen und bei** sollte er `400 Bad Request` den Body untersuchen **Streamable HTTP** . 401 und 403 stammen aus der ([Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)), nicht aus der Versionierung. Nach [nicht zurückzufallen, ist](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)Praxis `-32010` und eine bewusste Abweichung dieses Labs vom Wortlaut der Spezifikation. *6. Nicht unterstützt ist nicht fehlgeschlagen*: Beim alten Peer gilt |
| als nicht unterstützt, weil | nicht `resources` ist und kein `ServerCapabilities.Resources` gesendet wird. `null`gilt als nicht unterstützt, weil `resources/list` es nicht enthält, und es wird kein `get_alerts` gesendet. Ein `tools/list` Aufruf ohne das Token schlägt mit `tools/call` fehl, und der Client bleibt bei 2026-07-28 ohne `get_forecast` Praxis `-32010`Nicht unterstützt bedeutet, einen anderen Weg zu wählen. Fehlgeschlagen bedeutet, der Ursache nachzugehen. `initialize`. | *7. Negativfall für das Ausgabeschema.* Mit |
| geben beide Peers | zurück, und kein `--bad-output`gibt dieses Ergebnis in beiden Ären ohne Fehler zurück. `"temperature_c": "warm"` prüft es anhand des `conditions`. `CallToolAsync` und meldet `TryToolAsync` Server `outputSchema` MÜSSEN `failed`. | strukturierte Ergebnisse zurückgeben, die dem Ausgabeschema entsprechen, und Clients **SOLLTEN** sie validieren **tools** Jede Prüfung schlägt aus dem richtigen Grund fehl. Als die Berechtigungsprüfung in ([und die Schema-Prüfung deaktiviert wurden,](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

schlugen die Prüfungen 5 und 7 fehl, und der Lauf wurde mit Code 1 beendet:
`RefusePermissionDowngrade` Verhalten von SDK 2.4.1
Diese Verhaltensweisen ergeben sich aus den obigen Durchläufen und aus

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## in v2.4.1

Der Selbsttest prüft jedes einzelne Verhalten. Eine SDK-Änderung, die es verändert, lässt daher den
[`McpClientImpl.cs` Lauf](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
fehlschlagen.
Jeder JSON-RPC-Fehler bei der Probe führt zum Fallback

- **außer,** und `-32020`, `-32021`,
  L380-L392 `-32022`
  ([Dazu gehört auch](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  . Das SDK behandelt einen Berechtigungsfehler nicht besonders, `-32010`weshalb das Lab
  umschließt `ConnectAsync`.
- **. HTTP 400 und 404 führen zum Fallback. Andere Statuscodes nicht**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Ein 401 oder 403 wird als `HttpRequestException`gemeldet; daher weigert sich das SDK über HTTP
  bereits, einen Berechtigungsfehler als Ära zu interpretieren.
- **Bei einem Timeout der Probe erfolgt ein Fallback**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Der Client sendet für die Probe auch `notifications/cancelled` .
- **Ein festgelegter Client prüft trotzdem,** und löst anschließend den Fehler aus `McpException` vor
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Die Meldung lautet, dass der Server „den Initialize-Handshake zu verlangen scheint“,
  selbst wenn die Probe mit `-32010`zurückgewiesen wurde. Lies die Trace, um die
  tatsächliche Ursache zu finden.
- **Ein leeres Suchergebnis ist kein Signal für einen Fallback.** `{}` löst einen Fehler aus,
  `JsonException` weil erforderliche `DiscoverResult` Elemente fehlen. In der stdio-Tabelle der
  Lektion gilt „ein Ergebnis, das kein `DiscoverResult`ist“ als
  Legacy; das Python-Lab führt einen Fallback aus. Der C# Client schlägt stattdessen deutlich fehl.
- **Der Client validiert nicht `structuredContent`.** `CallToolAsync`
  gibt Inhalte zurück, die das `outputSchema` ohne Fehlermeldung. Validieren Sie sie
  selbst, wie `TryToolAsync` es tut.
- **Der stdio-Reader verwirft Zeilen, die kein JSON sind**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Ein Peer, der ungültige Daten schreibt, sieht genauso aus wie ein stummer Peer, und der Recorder
  kann diese Zeilen nicht sehen, weil er sich oberhalb des Parsers befindet.

`SchemaCheck` in `LabPolicy.cs` deckt nur die Schlüsselwörter ab, die die Schemas des Labs verwenden:
`type`, `enum`, `required`, `properties`, `items`, und das `false` Schema. In
der Produktion sollten Sie einen vollständigen JSON-Schema-2020-12-Validator verwenden.

## NICHT VERIFIZIERT

Diese Fälle werden nicht getestet, daher macht diese README keine Aussagen dazu, außer
dem, was der SDK-Quellcode besagt:

- **`-32022` mit einer gemeinsam unterstützten Version oder ohne eine solche.** Die eingefrorenen
  Peers unterstützen nur eine moderne Version und können daher den
  Wiederholungspfad des SDKs nicht auslösen
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` und `-32021` bei der Sonde.** Kein eingefrorener Peer sendet sie. Der
  Quellcode wirft beide erneut aus, ohne auf einen Fallback zurückzugreifen
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, Weiterleitungen und HTTP-Zeitüberschreitungen.** `http_peer.py` nur
  beantwortet 400, 401 und 403.
- **Linux und macOS.** Der Selbsttest wurde nur unter Windows bestanden. CI führt ihn unter
  `ubuntu-24.04`aus, was für dieses Projekt bislang noch nicht beobachtet wurde.
- **Kaltstarts.** Die antwortenden Peers erhalten ein 10-Sekunden-
  `DiscoverProbeTimeout`, wie die [C# Karte](../../cards/csharp.md) nahelegt.
  Der Selbsttest wurde noch nicht auf einem ausgelasteten Build-Agenten gemessen.
- **OAuth und `subscriptions/listen`.** Das Lab deckt keines von beiden ab.

Zurück zur [Lektionsübersicht](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->