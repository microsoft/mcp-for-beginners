# Rechner-Server für den .NET-Client

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Erstellen Sie den Rechner-Server, den der .NET-Client verwendet.

## Das lernen Sie

Starten Sie einen stdio-Server und verbinden Sie ihn mit dem zugehörigen Client.

## Voraussetzungen

Verwenden Sie das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Runtime 10.0.15) und einen vollständigen Klon des Repositorys.
Lesen Sie die [erste Client-Lektion](../../README.md).

## Erstellen und ausführen

Führen Sie in diesem Verzeichnis Folgendes aus:

```shell
dotnet build
dotnet run --no-build
```

Der Server wartet auf stdio-Anfragen und protokolliert Meldungen auf stderr. Das SDK übernimmt die Erkennung, protokollspezifische Metadaten für jede Anfrage und Ergebnisumschläge. Sein `add` Tool akzeptiert ganzzahlige Argumente `a` und `b`; `a=2, b=4` gibt zurück `Sum 6`.

Der [einfache Client](../dotnet/README.md) startet den erstellten Server automatisch. Lassen Sie dafür keinen separaten Serverprozess laufen.

## Testen

Folgen Sie im Stammverzeichnis des Repositorys [den .NET-Testanweisungen](../../../tests/dotnet/README.md). Die Testsuite verwendet einen strikten `2026-07-28` Client, um den Server zu erkennen, aufzulisten und aufzurufen `add`und Fehler bei nicht unterstützten Versionen ohne Initialisierungshandshake zu überprüfen.

## Fehlerbehebung

Wenn der Client den Server nicht starten kann, führen Sie `dotnet build` in diesem Verzeichnis aus
und prüfen Sie, ob das .NET 10 SDK ausgewählt ist.

## Überprüfen Sie Ihr Verständnis

Benötigt der .NET-Client einen separaten Serverprozess? Nein. Der Client
startet den kompilierten Server automatisch.

## Zusammenfassung

Der zugehörige Client startet diesen kompilierten Server als Unterprozess.

## Wie geht es weiter?

Führen Sie den [einfachen .NET-Client aus](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->