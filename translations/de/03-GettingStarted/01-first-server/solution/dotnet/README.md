# .NET: erster Server

Diese Lektion richtet sich nach der [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Führen Sie einen lokalen .NET-Server aus, der ein Additionstool bereitstellt.

## Was Sie lernen

Starten Sie den Server über stdio und untersuchen Sie sein Tool.

## Voraussetzungen

Verwenden Sie das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Laufzeit 10.0.15). Für Inspector 2.18.0 installieren Sie [Node.js 26.14.0 LTS](https://nodejs.org/).
Führen Sie die folgenden Befehle in diesem Verzeichnis aus.
Lesen Sie die [Lektion zum ersten Server](../../README.md).

Das SDK verwaltet `server/discover`, Versions- und Capability-Metadaten pro Anfrage sowie `resultType` Felder. Im automatisierten Test wird die Protokollversion fest vorgegeben, damit nicht unbemerkt auf einen älteren Handshake zurückgegriffen werden kann.

## –1– Abhängigkeiten installieren

```bash
dotnet restore
```

## –2– Beispiel ausführen

```bash
dotnet run
```

Der Server verwendet den stdio-Transport: Er wartet über stdin auf einen Client und schreibt seine Protokollmeldungen nach stderr. Drücken Sie `Ctrl+C` zum Beenden.

## –3– Beispiel testen

Inspector startet eine eigene Serverinstanz. Daher müssen Sie den Server aus Schritt 2 nicht weiterlaufen lassen. Führen Sie den folgenden Befehl aus:

Erstellen Sie zuerst den Build und starten Sie dann den kompilierten Server, damit Paketwiederherstellung oder Build-Ausgaben das Protokoll nicht beeinträchtigen:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Dadurch sollte ein Webserver mit einer visuellen Oberfläche gestartet werden, über die Sie das Beispiel testen können.

Sobald der Server verbunden ist, versuchen Sie, die Tools aufzulisten und `add`, mit den Argumenten 2 und 4. Das Ergebnis sollte `Sum 6` enthalten.

### Testen im CLI-Modus

Sie können ihn direkt im CLI-Modus starten, indem Sie den folgenden Befehl ausführen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Die Liste sollte `add` und seine ganzzahligen Argumente `a` sowie `b`enthalten. Vollständige
Antworten enthalten Protokollfelder wie `resultType`, `ttlMs`und
`cacheScope`. Serverprotokolle können auch auf stderr erscheinen.

> [!NOTE]
> Die C# -Methode wird aufgerufen `Add`, aber das MCP C# SDK veröffentlicht Toolnamen in snake_case, daher heißt das Tool `add`.

Um ein Tool aufzurufen, geben Sie Folgendes ein:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Das Toolergebnis sollte `Sum 3`.

> [!TIP]
> Weitere Informationen zum [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatisierter Protokolltest

Wenn Sie das vollständige Repository geklont haben, folgen Sie [den .NET-Testanweisungen](../../../tests/dotnet/README.md). Dabei werden dieser Server erstellt und die Erkennung, die Toolauflistung, `add`sowie die Zurückweisung einer nicht unterstützten Protokollversion überprüft.

Falls Ihre npm-Registry die angeheftete Inspector-Version nicht enthält, erklären die verlinkten
Testanweisungen, wie Sie sie aus dem Quellcode erstellen. Behalten Sie
`--protocol-era modern` bei, damit nicht der veraltete CLI-Standard verwendet wird.

## Fehlerbehebung

Wenn Inspector den Server nicht starten kann, prüfen Sie, ob `dotnet build` abgeschlossen wurde und
die kompilierte DLL unter dem oben angegebenen Pfad vorhanden ist.

## Testen Sie Ihr Verständnis

Warum sollten Sie vor dem Start von Inspector einen Build ausführen? Durch das Starten des kompilierten Servers wird vermieden,
Build-Ausgaben in den stdio-Protokollstream zu schreiben.

## Zusammenfassung

Inspector startet den Server und ruft sein Additionstool über stdio auf.

## Wie geht es weiter

Fahren Sie fort mit [Ihrem ersten Client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->