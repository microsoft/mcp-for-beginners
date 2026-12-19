# Die .NET-Beispiele lokal testen

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sie verwendet das offizielle C# SDK 2.4.1.

## Das lernst du

Verwende diese optionale Referenz für Fortgeschrittene zusammen mit
[Testen und Debuggen](../../08-testing/README.md).
Sie ist Teil der für diese Lektion veranschlagten 45–90 Minuten, ohne Einrichtungszeit.
Du erstellst die Beispiele, führst eine lokale Prüfung über fünf Server hinweg aus und unterscheidest ein
Tool-Ergebnis von einem Test mit einem Live-Modell.

## Voraussetzungen

Schließe zuerst ab: [Erster .NET-Server](../../01-first-server/solution/dotnet/README.md).
Eine Auffrischung zu Clients, Tools und Transporten findest du unter
[Grundlegende Konzepte](../../../01-CoreConcepts/README.md).
Verwende einen vollständigen Klon des Repositorys, PowerShell 7 und das
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(Runtime 10.0.15). Die Runtime allein reicht nicht aus, um die Beispiele zu erstellen.

Wenn das SDK nicht in `PATH`setze `DOTNET_HOST_PATH` auf dessen `dotnet`
ausführbare Datei und `DOTNET_ROOT` auf dessen Installationsverzeichnis.

## So funktioniert die Prüfung

Ein *Smoke-Test* prüft einige wesentliche Vorgänge von Anfang bis Ende. Dieser startet
die kompilierten Debug-Assemblys (DLLs), ermittelt die Funktionen jedes Servers und
ruft dessen Tools auf. Ein lokaler Ersatz beantwortet die Modellanfrage; Cloud-
Anmeldedaten sind nicht erforderlich.

## Erstellen und ausführen

### Schritt 1: Beispiele erstellen

Führe im Stammverzeichnis des Repositorys diesen PowerShell-Block aus:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Schritt 2: Smoke-Test ausführen

Führe im selben Terminal Folgendes aus:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Die letzten beiden Zeilen einer erfolgreichen Ausführung lauten:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Falls PowerShell kein SDK findet, führe `& $dotnet --list-sdks` aus und suche nach
`10.0.404`. Falls eine DLL fehlt, wiederhole Schritt 1 im Stammverzeichnis des Repositorys:
Der Runner sucht nach `bin/Debug/net10.0`, nicht nach einem Release-Build.

## Was die Tests abdecken

Der Client fordert `2026-07-28` an, ohne auf eine ältere Version zurückzugreifen.
Er verwendet `server/discover` um herauszufinden, was jeder Server unterstützt, `tools/list`
um dessen Tools aufzulisten, und `tools/call` um jedes einzelne aufzurufen. Die Tests prüfen außerdem
Ergebnistypen, Cache-Informationen, eine reproduzierbare Reihenfolge und den Fehler für eine nicht unterstützte
Version (`-32022`). HTTP-Anfragen enthalten ihre Routing-Informationen selbst;
sie benötigen weder einen älteren Initialisierungs-Handshake noch einen Sitzungsheader.

Unit-Tests für die Arithmetik prüfen den Rechner direkt, auch Primzahlen
und Division durch null. Der einfache Client muss `Result: Sum 4`ausgeben. Der
Modell-Client wird vom Ersatz dazu aufgefordert, `add`aufzurufen; ohne interaktive Genehmigung
lehnt der Client den Aufruf ab, bevor er ihn an den MCP-Server sendet.

Der Runner kompiliert außerdem das tatsächliche `02-client/client_example_csharp.cs`
in einem temporären Projekt und führt es mit dem echten Stdio-Server aus.

Drei Vertragsprüfungen legen das SDK-Verhalten fest, das sich durch ein Versionsupgrade ändern könnte.
Jede startet einen In-Process-Server und -Client und liest das JSON auf der Leitung aus:

- **Protokollversion festlegen.** Ein Client mit `McpClientOptions.ProtocolVersion` auf
  `2026-07-28` sendet diese Version in jeder Anfrage im `_meta`. Bei einem Server,
  der nur `2025-11-25`unterstützt, schlägt der Aufruf fehl, statt auf
  `initialize`.
- **Strukturierte Nullable-Ausgabe.** Ein `null` Element, das im Ausgabeschema des Tools als erforderlich festgelegt ist, wird als
  geschrieben, und ein skalares `null`Ergebnis wird `null` akzeptiert. Ein Schema, das
  nicht zulässt, `null` weist es zurück.
- **Annotierte Inhalte.** Inhalte, `annotations` (Zielgruppe und Priorität) sowie
  Ressourcenverknüpfungen `icons` werden unverändert zurückgegeben. Eine unbekannte Zielgruppenrolle wird abgelehnt.

Die Prüfungen auf Nullable-Werte und annotierte Inhalte schlagen mit C# SDK 2.4.0 fehl, bei dem
erforderliche `null` Elemente ausgelassen und `-32603` bei annotierten Inhalten zurückgegeben wurden. Version
2.4.1 behob beide Probleme.

Diese Server stellen Tools, aber keine Ressourcen oder Prompts bereit. Die Testsuite
prüft keine Live-Cloud-Aufrufe, Docker, Bereitstellung, interaktive Editoren oder
Ahead-of-Time-Veröffentlichung (das Erstellen einer eigenständigen ausführbaren Datei).
Es sind weder Anmeldedaten noch kostenpflichtige Dienste erforderlich.

## Prüfungen mit der Inspector-CLI

Um ein einzelnes Ergebnis selbst zu untersuchen, verwende Node.js 26.14.0 LTS und
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Dieser optionale Schritt ist unabhängig von den SDK-Tests.

Übergib `--protocol-era modern` um das Protokoll dieser Lektion zu testen. Starte eine
kompilierte DLL statt `dotnet run` damit keine Build-Ausgabe
auf der Verbindung erscheint. Falls deine Registry nicht die festgelegte Inspector-
Version enthält, verwende statt einer älteren Version das passende Quellcode-Release.

Folge der Anleitung [zum Erstellen von Inspector aus dem Quellcode](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
bis zur Versionsprüfung. In dieser PowerShell-Sitzung enthält `$inspector` den
absoluten Pfad zur erstellten CLI-Datei. Wechsle zurück ins Stammverzeichnis dieses Repositorys,
liste dann die Tools des ersten Servers auf und rufe `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Die Auflistung enthält `add`; der Aufruf gibt Text `Sum 6`zurück. Für HTTP starte zuerst das
HTTP-Beispiel und ersetze die Argumente für ausführbare Datei und DLL durch
`http://127.0.0.1:3001/mcp --transport http`. Verwende den Toolnamen `add_numbers`;
, der Ergebnistexte ist `6`. Die JSON-Ausgabe der CLI verpackt die Tooldaten in `result`.
Mit diesen Befehlen wird die interaktive Inspector-Benutzeroberfläche nicht geprüft.

## Scan nativer Abhängigkeiten

Um die Projekte und die von ihnen abhängigen Pakete zu prüfen, verwende dieselbe
PowerShell-Sitzung wie in Schritt 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Berücksichtige sowohl die Ausgabe des Scanners als auch dessen Exitcode. Auch ein erfolgreicher Befehl kann
verwundbare Pakete melden; eine nicht verfügbare Hinweisquelle bedeutet nicht, dass der Scan
keine Probleme gefunden hat.

## Überprüfe dein Verständnis

Warum führt der simulierte Modellaufruf das Tool nicht aus? Der Test wird ohne
interaktive Genehmigung ausgeführt, daher lehnt der Client den vorgeschlagenen Aufruf ab.

## Zusammenfassung und nächster Schritt

Die lokalen Prüfungen verbinden einen echten Client mit den Beispielen, ohne ein Live-
Modell aufzurufen. Kehre zurück zu [Testen und Debuggen](../../08-testing/README.md) um
eine Prüfung für deinen eigenen Server auszuwählen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->