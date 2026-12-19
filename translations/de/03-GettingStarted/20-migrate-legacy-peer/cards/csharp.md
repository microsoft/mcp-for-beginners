# C# Migrationskarte

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie diese Karte, um einen C# MCP-Peer von der Revision 2025-11-25 auf
2026-07-28 mit dem offiziellen C# SDK 2.4.1 umzustellen. Sie behandelt das Patch-Update von 2.4.0 auf 2.4.1
zustandsloses HTTP, Discovery-First-Clients, veraltete APIs und den Speicherort der
Tasks-Erweiterung.

## Bibliothek auswählen

- **Offizielles SDK.** Verwenden Sie das C# SDK 2.4.1 mit .NET SDK 10.0.404 (Laufzeit 10.0.15),
  mit `net10.0`. C# ist Tier 1 in der
  [SDK-Liste](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: Hosting, Dependency Injection und stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable-HTTP-Server
    (`WithHttpTransport` und `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ist in beiden Paketen enthalten.
- **Ein Paket, beide Revisionen.** Anders als bei Java gibt es kein separates „modernes“
  Paket. Die Revision wird mit `ProtocolVersion` auf dem Server und den
  Clientoptionen ausgewählt.

## Von 2.4.0 auf 2.4.1

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
wurde am 04.12.2026 veröffentlicht. Es handelt sich um ein Serialisierungs-Patch, nicht um eine Protokolländerung. Die
[Vergleichsansicht](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
berührt weder den Discovery- noch den Aushandlungscode des Clients. Die drei Änderungen:

- **Kommentierte Inhalte
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  In 2.4.0 ließen sich Inhalte mit `annotations` und Ressourcenlinks mit `icons`
  nicht serialisieren. Der Client erhielt `-32603` „Ein Fehler ist aufgetreten.“ 2.4.1
  behebt das Problem.
- **Null-Eigenschaften
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Die Standard-Serialisierungsoptionen schreiben jetzt `null` benutzerdefinierte Eigenschaften,
  in `structuredContent` und in Toolargumente, die Clients senden. Protokoll
  Typen lassen weiterhin Null-Mitglieder aus. Ein Tasks-Server schreibt jetzt immer `ttlMs`
  (`null` bedeutet unbegrenzt), und ein Tasks-Client mit 2.4.0 kann
  `"ttlMs": null`nicht lesen. Aktualisieren Sie zuerst die Tasks-Clients oder legen Sie für den Store einen endlichen Wert fest.
  `DefaultTimeToLive`.
- **Sampling-Medien
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling-Bild- und Audiodaten werden nicht mehr doppelt base64-kodiert.

Keine dieser Änderungen wirkt sich auf die Aufrufe aus, die in den Beispielen dieser Lektion verwendet werden. Jedes C# Beispiel
wurde erstellt mit `0 Warning(s)` und `0 Error(s)` und bestand seine Testsuite auf beiden
Versionen. Die Vertragsprüfungen in
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) belegen die beiden
Fehlerbehebungen. Unter 2.4.0 schlagen sie erwartungsgemäß fehl:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: Zustandsloses HTTP ist der Standard

`HttpServerTransportOptions.SessionMode` ist standardmäßig
`HttpServerSessionMode.Stateless` ab dem 2026-07-28 (SEP-2567). `Stateless` ist
eine Komforteigenschaft für `SessionMode`: `Stateless = true` wählt aus
`HttpServerSessionMode.Stateless`. Die Beispiele in dieser Lektion setzen sie explizit, damit die
Absicht erkennbar ist:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | Anfragen vom 2026-07-28 | `initialize` Clients |
| --- | --- | --- |
| `Stateless` (Standard) | Wird pro Anfrage bereitgestellt. Kein `Mcp-Session-Id`; GET, DELETE und `/sse` sind deaktiviert. | Keine Sitzung; jede Anfrage steht für sich. |
| `Stateful` | Wird abgelehnt mit `-32022`, sodass ein Client mit zwei Pfaden zurückschaltet. | Eine Sitzung wird erstellt. |
| `StatefulForInitializeClients` | Wird am selben Endpunkt pro Anfrage bereitgestellt. | Eine Sitzung wird erstellt. Damit lassen sich Clients schrittweise migrieren. |

Im zustandslosen Modus können keine Anfragen vom Server an den Client gesendet werden. Verwenden Sie stattdessen Anfragen mit mehreren Roundtrips
Anfragen (`input_required`) stattdessen; siehe
[Lektion 18](../../18-multi-round-trip/README.md). Die Optionen, die nur mit Sitzungen
sinnvoll sind, etwa `IdleTimeout`, `MaxIdleSessionCount`und
`EventStreamStore`, sind unter `MCP9006`.

`McpServerOptions.ProtocolVersion` veraltet. Legt fest, was der Server akzeptiert:

- `null`: alle fünf Revisionen. `initialize` Clients erhalten die angeforderte Version
  oder `2025-11-25`. Discovery-Clients erhalten `2026-07-28`.
- `"2026-07-28"`: Der Server lehnt `initialize`.
- einen früheren Wert ab: Der Server lehnt Metadaten pro Anfrage für 2026-07-28 ab.

## Client: zuerst Discovery, dann Fallback

`McpClientOptions.ProtocolVersion` steuert die Aushandlung:

- **`null` (Standard).** Der Client bevorzugt 2026-07-28 und führt mit
  `server/discover`eine Probe aus. Wenn die Probe einen Fehler zurückgibt oder eine Zeitüberschreitung auftritt, fällt er auf den
  `initialize` Handshake zurück und wechselt zu einer vom Server angebotenen Version.
- **`"2026-07-28"`.** Dies ist sowohl die angeforderte als auch die Mindestversion.
  Der Client führt niemals ein Fallback aus, sondern löst stattdessen `McpException` aus. Jede
  Anfrage enthält `io.modelcontextprotocol/protocolVersion` in `_meta`.
- **Eine frühere Version, z. B. `"2025-11-25"`.** Der Client überspringt die Probe
  und verwendet `initialize`.

Die Probe wartet `DiscoverProbeTimeout`, standardmäßig 5 Sekunden. Ein stdio-Unterprozess beim Kaltstart, etwa
beim `dotnet` Laden einer DLL auf einem stark ausgelasteten Build-Agent, kann die Zeitüberschreitung überschreiten.
Ein Client mit festgelegter Version löst dann „Der Server unterstützt die angeforderte
Protokollversion '2026-07-28' nicht“ aus, und ein Client ohne festgelegte Version wechselt stillschweigend zurück zu
`initialize`. Erhöhen Sie bei Peers mit Kaltstart die Zeitüberschreitung:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Dies trat bei der Validierung von 2.4.1 auf. Als mehrere Testsuiten gleichzeitig liefen,
schlugen die Tests des stdio-SDK-Clients in den Lektionen 17 und 18 mit diesem Fehler fehl. Bei
separater Ausführung bestanden beide Testsuiten zweimal.

## Veraltete APIs geben Warnungen zur Kompilierzeit aus

Roots, Sampling und Logging verwenden dieselbe Diagnose- `MCP9005`. Jede Meldung lautet
„Die *Funktion* Funktion ist seit der Spezifikationsversion 2026-07-28 veraltet
und kann in einer zukünftigen Version entfernt werden. Weitere Informationen finden Sie unter SEP-2577.“
Betroffene Mitglieder:

- Roots: `McpClientHandlers.RootsHandler` und `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, beide `McpServer.SampleAsync`
  Überladungen, `McpServer.AsSamplingChatClient`, und
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Behandeln Sie jede Warnung als Migrationsaufgabe. Ersetzen Sie Anfragen vom Server an den Client durch
Anfragen mit mehreren Roundtrips, statt die Warnung zu unterdrücken. Wenn Sie
einen Aufruf für ältere Peers beibehalten müssen, unterdrücken Sie `MCP9005` nur für diesen Aufruf. Weitere
veraltete APIs, nach denen Sie suchen sollten: `MCP9004` (veraltetes SSE), `MCP9006` (nur für Sitzungen verfügbare
HTTP-Optionen)und `MCP9007` (`AuthorizationRedirectDelegate`; verwenden Sie
`AuthorizationCallbackHandler`). Siehe die
[Diagnoseliste](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Die C# Beispiele in diesem Repository werden ohne Warnungen erstellt, daher
rufen sie diese APIs nicht auf.

## Tasks ist ein separates Paket

Die Tasks-Erweiterung wird bereitgestellt als
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Das zugehörige Paket hängt genau von `ModelContextProtocol [2.4.1]`ab. Aktualisieren Sie beide
gemeinsam. Es ist nicht als experimentell gekennzeichnet.

- Server: `WithTasks(store)` kündigt an `io.modelcontextprotocol/tasks` und
  stellt bereit `tasks/get`, `tasks/update`und `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`und
  `CallToolWithPollingAsync`.

Zwei Lücken müssen Sie selbst schließen:

- `InMemoryMcpTaskStore` bindet eine Aufgabe nicht an den Aufrufer.
- Der `tasks/cancel` Handler bestätigt die Anfrage, selbst wenn der Store
  sie ablehnt. Um einen Abbruch abzulehnen, muss der Store eine Ausnahme auslösen.

Das [C# Tasks-Beispiel](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
zeigt die optionale Aktivierung, Abfragen, Abbruch und einen Store, der jede Aufgabe an ihren Aufrufer bindet.

## Ausführen

Verwenden Sie .NET SDK 10.0.404 und Python 3.13.17. Die Python-Tests verwenden nur die
Standardbibliothek. Jeder Block beginnt im Stammverzeichnis des Repositorys.

Zustandsloser Kern
([Lektion 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Mehrere Roundtrips
([Lektion 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Rauchtests für Modul 03 und SDK-Vertragsprüfungen: Erstellen Sie die sieben aufgeführten Projekte
im [.NET-Testhandbuch](../../tests/dotnet/README.md)und führen Sie dann Folgendes aus:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Unter 2.4.1 sind folgende Ergebnisse zu erwarten:

- **Erstellt:** `0 Warning(s)` und `0 Error(s)` für jedes Projekt.
- **Protokolltest zu Lektion 17:** `Ran 5 tests` und `OK`.
- **Transkripttest zu Lektion 17:** `Ran 1 test` und `OK`. Der Test spielt alle
  neun Schritte des gemeinsamen Wire-Transkripts erneut ab, von
  `first-request-without-discovery` bis `missing-envelope`.
- **Protokolltest zu Lektion 18:** `Ran 5 tests` und `OK`.
- **Rauchtests:** drei `PASS contract` Zeilen (Protokoll-Pin, nullable
  strukturierte Ausgabe und kommentierte Inhalte), danach
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** fünf `PASS` Prüfungen, danach
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Diese Prüfungen decken Discovery, den Umschlag pro Anfrage und Versionsfehler,
Cache-Hinweise, an den Aufrufer gebundene Handles, Anfragen mit mehreren Roundtrips und die Tasks-Erweiterung ab. Sie decken weder
noch Autorisierung ab. `subscriptions/listen` Autorisierung.

## Übung mit dem alten Peer ausführen

Der [C# Migrations-Selbsttest](../solution/csharp/README.md) steuert die eingefrorenen
Python-Peers in [`solution/python`](../solution/python/README.md) mit SDK
2.4.1. Er zeichnet den Wire-Verkehr auf und weist nach, welche Revision ausgeführt wurde. Sie benötigen Python
3.10 oder höher auf Ihrem System. `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Erwarten Sie sieben `PASS` Prüfungen, danach
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Der Lauf bestätigt das oben beschriebene Clientverhalten und zeigt Einzelheiten, die in dieser
Karte nicht anderweitig behandelt werden:

- **Jeder JSON-RPC-Fehler bei der Probe führt zu einem Fallback,** einschließlich `-32601`,
  `-32602`, `-32000`, und dem Berechtigungsfehler `-32010`. Über stdio sendet der
  Client ohne festgelegte Version `initialize` nach einem `-32010`. Der
  `ConnectAsync` Wrapper des Labs hält das `initialize` auf, bevor es den Wire-Verkehr erreicht.
- **HTTP 401 und 403 führen nicht zu einem Fallback.** Sie werden als
  `HttpRequestException`angezeigt, und nur `server/discover` wird gesendet. Eine leere
  HTTP-400-Antwort führt zu einem Fallback.
- **Bei einer Zeitüberschreitung der Probe wird `notifications/cancelled`,** gesendet, dann `initialize`.
- **führt ein Client mit festgelegter Version weiterhin eine Probe aus,** und löst dann `McpException` vor
  `initialize`aus. Nach einem `-32010`lautet die Meldung weiterhin, dass der Server „anscheinend
  den Initialize-Handshake erfordert“. Lesen Sie daher die Ablaufverfolgung, um die tatsächliche Ursache zu finden.
- **Ein leeres `{}` Discovery-Ergebnis löst `JsonException`** aus, statt ein Fallback
  auszuführen.
- **Der Client validiert `structuredContent` nicht gegen `outputSchema`.**
  Validieren Sie es selbst.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->