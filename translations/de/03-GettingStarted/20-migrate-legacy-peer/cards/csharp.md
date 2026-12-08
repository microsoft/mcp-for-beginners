# C#-Migrationskarte

> Diese Lektion zielt auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ab.

Verwende diese Karte, um eine C#-MCP-Gegenstelle von der Revision 2025-11-25 auf
2026-07-28 mit dem offiziellen C#-SDK 2.4.1 umzustellen. Sie behandelt den Patch von 2.4.0 auf 2.4.1,
zustandsloses HTTP, Clients mit vorrangiger Erkennung, veraltete APIs und den Ort, an dem sich die
Tasks-Erweiterung befindet.

## Bibliothek auswählen

- **Offizielles SDK.** Verwende C# SDK 2.4.1 mit .NET SDK 10.0.404 (Runtime 10.0.15),
  mit Ziel `net10.0`. C# ist Tier 1 in der
  [SDK-Liste](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: Hosting, Abhängigkeitsinjektion und stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable-HTTP-Server
    (`WithHttpTransport` und `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 wird über beide Pakete eingebunden.
- **Ein Paket, beide Revisionen.** Anders als bei Java gibt es kein separates „modernes“
  Paket. Du wählst die Revision mit `ProtocolVersion` in den Server- und
  Clientoptionen aus.

## Von 2.4.0 auf 2.4.1

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
wurde am 2026-12-04 veröffentlicht. Es handelt sich um einen Serialisierungs-Patch, nicht um eine Protokolländerung. Die
[Vergleichsansicht](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
betrifft nicht den Erkennungs- oder Aushandlungscode des Clients. Die drei Änderungen:

- **Annotierter Inhalt
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  In 2.4.0 ließ sich Inhalt mit `annotations` und Ressourcenlinks mit `icons`
  nicht serialisieren. Der Client erhielt `-32603` „Ein Fehler ist aufgetreten.“ 2.4.1
  behebt das.
- **Null-Eigenschaften
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Die Standard-Serialisierungsoptionen schreiben jetzt `null` benutzerdefinierte Eigenschaften,
  sowohl in `structuredContent` als auch in Toolargumenten, die Clients senden. Protokoll-
  typen lassen weiterhin Null-Mitglieder aus. Ein Tasks-Server schreibt jetzt immer `ttlMs`
  (`null` bedeutet unbegrenzt), und ein Tasks-Client mit Version 2.4.0 kann
  `"ttlMs": null` nicht lesen. Aktualisiere zuerst die Tasks-Clients oder gib dem Speicher einen endlichen
  `DefaultTimeToLive`.
- **Sampling-Medien
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling-Bild- und Audiodaten werden nicht mehr zweimal base64-kodiert.

Keine dieser Änderungen wirkt sich auf die Aufrufe aus, die in den Beispielen der Lektion verwendet werden. Alle C#-Beispiele
wurden mit `0 Warning(s)` und `0 Error(s)` erstellt und bestanden ihre Tests auf beiden
Versionen. Die Vertragsprüfungen in
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) belegen die beiden
Korrekturen. Unter 2.4.0 schlagen sie aus dem richtigen Grund fehl:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: Zustandsloses HTTP ist die Standardeinstellung

`HttpServerTransportOptions.SessionMode` verwendet standardmäßig
`HttpServerSessionMode.Stateless` seit 2026-07-28 (SEP-2567). `Stateless` ist
eine Komforteigenschaft für `SessionMode`: `Stateless = true` wählt
`HttpServerSessionMode.Stateless` aus. Die Beispiele der Lektion setzen dies explizit, damit die
Absicht ersichtlich ist:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | Anfragen vom 2026-07-28 | `initialize`-Clients |
| --- | --- | --- |
| `Stateless` (Standard) | Wird pro Anfrage bedient. Kein `Mcp-Session-Id`; GET, DELETE und `/sse` sind deaktiviert. | Keine Sitzung; jede Anfrage steht für sich. |
| `Stateful` | Wird mit `-32022` abgelehnt, sodass ein Client mit beiden Pfaden zurückstuft. | Sitzung erhalten. |
| `StatefulForInitializeClients` | Wird am selben Endpunkt pro Anfrage bedient. | Sitzung erhalten. Damit lassen sich Clients schrittweise migrieren. |

Im zustandslosen Modus kann der Server keine Anfragen an Clients senden. Verwende stattdessen Anfragen mit mehreren
Roundtrips (`input_required`); siehe
[Lektion 18](../../18-multi-round-trip/README.md). Optionen, die nur mit Sitzungen
sinnvoll sind, etwa `IdleTimeout`, `MaxIdleSessionCount` und
`EventStreamStore`, sind unter `MCP9006` veraltet.

`McpServerOptions.ProtocolVersion` legt fest, was der Server akzeptiert:

- `null`: alle fünf Revisionen. `initialize`-Clients erhalten die Version, nach der sie fragen,
  oder `2025-11-25`. Clients mit Erkennung erhalten `2026-07-28`.
- `"2026-07-28"`: Der Server lehnt `initialize` ab.
- Ein älterer Wert: Der Server lehnt Metadaten pro Anfrage von 2026-07-28 ab.

## Client: erst Erkennung, dann Fallback

`McpClientOptions.ProtocolVersion` steuert die Aushandlung:

- **`null` (Standard).** Der Client bevorzugt 2026-07-28 und prüft mit
  `server/discover`. Wenn die Prüfung fehlschlägt oder eine Zeitüberschreitung eintritt, wechselt er zum
  `initialize`-Handshake und stuft auf eine vom Server angebotene Version zurück.
- **`"2026-07-28"`.** Dies ist sowohl die angeforderte als auch die Mindestversion.
  Der Client wechselt niemals auf eine frühere Version zurück, sondern löst stattdessen `McpException` aus. Jede
  Anfrage enthält `io.modelcontextprotocol/protocolVersion` in `_meta`.
- **Eine ältere Version, etwa `"2025-11-25"`.** Der Client überspringt die Prüfung
  und verwendet `initialize`.

Die Prüfung wartet `DiscoverProbeTimeout`, standardmäßig 5 Sekunden. Ein untergeordnetes stdio-
Programm mit langsamem Start, etwa `dotnet`, das eine DLL auf einem ausgelasteten Build-Agent lädt, kann
die Frist verpassen. Ein Client mit festgelegter Version löst dann „Der Server unterstützt die angeforderte
Protokollversion '2026-07-28' nicht“ aus, und ein Client ohne feste Version wechselt unbemerkt zurück zu
`initialize`. Erhöhe die Zeitüberschreitung für Gegenstellen mit langsamem Start:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Das trat bei der Validierung von 2.4.1 auf. Als mehrere Testsuiten gleichzeitig liefen,
schlugen die stdio-SDK-Clienttests in Lektion 17 und 18 mit diesem Fehler fehl. Bei
einzelnem Lauf bestanden beide Testsuiten zweimal.

## Veraltete APIs erzeugen Compilerwarnungen

Roots, Sampling und Logging verwenden dieselbe Diagnose `MCP9005`. Jede Meldung lautet
„Die Funktion *feature* ist seit der Spezifikationsversion 2026-07-28 veraltet
und kann in einer zukünftigen Version entfernt werden. Weitere Informationen finden Sie unter SEP-2577.“
Betroffene Member:

- Roots: `McpClientHandlers.RootsHandler` und `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, beide `McpServer.SampleAsync`-
  Überladungen, `McpServer.AsSamplingChatClient` und
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Behandle jede Warnung als Migrationsaufgabe. Stelle Anfragen vom Server an den Client auf
Anfragen mit mehreren Roundtrips um, statt die Warnung zu unterdrücken. Wenn du einen Aufruf
für ältere Gegenstellen beibehalten musst, unterdrücke `MCP9005` nur um diesen Aufruf herum. Weitere
veraltete APIs, nach denen du suchen solltest: `MCP9004` (altes SSE), `MCP9006` (nur für Sitzungen geltende
HTTP-Optionen) und `MCP9007` (`AuthorizationRedirectDelegate`; verwende
`AuthorizationCallbackHandler`). Siehe die
[Liste der Diagnosen](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Die C#-Beispiele in diesem Repository werden ohne Warnungen erstellt, daher rufen sie keine dieser
APIs auf.

## Tasks ist ein separates Paket

Die Tasks-Erweiterung wird als
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1) ausgeliefert.
Ihr Paket hängt genau von `ModelContextProtocol [2.4.1]` ab, aktualisiere also beide
gemeinsam. Sie ist nicht als experimentell gekennzeichnet.

- Server: `WithTasks(store)` kündigt `io.modelcontextprotocol/tasks` an und
  stellt `tasks/get`, `tasks/update` und `tasks/cancel` bereit.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync` und
  `CallToolWithPollingAsync`.

Zwei Lücken musst du selbst schließen:

- `InMemoryMcpTaskStore` verknüpft eine Aufgabe nicht mit ihrem Aufrufer.
- Der Handler `tasks/cancel` bestätigt die Anfrage auch dann, wenn der Speicher
  sie ablehnt. Um einen Abbruch abzulehnen, muss der Speicher eine Ausnahme auslösen.

Das [C#-Tasks-Beispiel](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
zeigt die optionale Aktivierung, das Abrufen, den Abbruch und einen Speicher, der jede Aufgabe mit ihrem Aufrufer verknüpft.

## Ausführen

Verwende .NET SDK 10.0.404 und Python 3.13.17. Die Python-Tests verwenden nur die
Standardbibliothek. Jeder Block wird vom Stammverzeichnis des Repositorys aus gestartet.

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

Smoke-Tests für Modul 03 und SDK-Vertragsprüfungen: Erstelle die sieben im
[.NET-Testleitfaden](../../tests/dotnet/README.md) aufgeführten Projekte und führe dann Folgendes aus:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Erwarte unter 2.4.1 die folgenden Ergebnisse:

- **Builds:** `0 Warning(s)` und `0 Error(s)` für jedes Projekt.
- **Protokolltest von Lektion 17:** `Ran 5 tests` und `OK`.
- **Transkript-Test von Lektion 17:** `Ran 1 test` und `OK`. Der Test spielt alle
  neun Schritte des gemeinsamen Wire-Transkripts erneut ab, von
  `first-request-without-discovery` bis `missing-envelope`.
- **Protokolltest von Lektion 18:** `Ran 5 tests` und `OK`.
- **Smoke-Tests:** drei `PASS contract`-Zeilen (Protokoll-Pin, nullable
  strukturierte Ausgabe und annotierter Inhalt), danach
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** fünf `PASS`-Prüfungen, danach
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Diese Prüfungen decken Erkennung, die Umschließung pro Anfrage und Versionsfehler,
Cache-Hinweise, an Aufrufer gebundene Handles, Anfragen mit mehreren Roundtrips und die Tasks-
Erweiterung ab. Sie decken `subscriptions/listen` oder Autorisierung nicht ab.

## Übung mit einer alten Gegenstelle ausführen

Der [C#-Migrations-Selbsttest](../solution/csharp/README.md) steuert die eingefrorenen
Python-Gegenstellen in [`solution/python`](../solution/python/README.md) mit SDK
2.4.1 an. Er zeichnet die Kommunikation auf dem Wire auf und weist nach, welche Revision ausgeführt wurde. Du brauchst Python
3.10 oder höher in deinem `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Erwarte sieben `PASS`-Prüfungen, danach
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Der Lauf bestätigt das oben beschriebene Clientverhalten und zeigt Details, die diese
Karte sonst nicht behandelt:

- **Jeder JSON-RPC-Fehler bei der Prüfung führt zum Fallback,** einschließlich `-32601`,
  `-32602`, `-32000` und des Berechtigungsfehlers `-32010`. Über stdio sendet der
  Client ohne feste Version `initialize` nach einem `-32010`. Der
  `ConnectAsync`-Wrapper des Labors fängt dieses `initialize` ab, bevor es das Wire erreicht.
- **HTTP 401 und 403 führen nicht zum Fallback.** Sie werden als
  `HttpRequestException` ausgegeben, und nur `server/discover` wird gesendet. Ein leerer
  HTTP 400 führt zum Fallback.
- **Bei einer Zeitüberschreitung der Prüfung wird `notifications/cancelled` gesendet,** danach `initialize`.
- **Ein Client mit fester Version prüft weiterhin,** löst dann aber `McpException` aus, bevor
  `initialize` gesendet wird. Nach einem `-32010` lautet die Meldung weiterhin, dass der Server „offenbar
  den Initialize-Handshake erfordert“, lies also den Trace, um die tatsächliche Ursache zu erfahren.
- **Ein leeres Erkennungsergebnis von `{}` löst `JsonException` aus,** statt
  zum Fallback zu wechseln.
- **Der Client validiert `structuredContent` nicht gegen `outputSchema`.**
  Validiere es selbst.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->