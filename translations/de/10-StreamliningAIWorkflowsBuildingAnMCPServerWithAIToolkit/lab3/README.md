# Labor 3: Einen Wetterserver erstellen und debuggen

Ein typisiertes Wetter-Tool, eine Ressource und einen Prompt mit dem MCP SDK veröffentlichen **2.3.0**,
und ihr Verhalten über stdio und Streamable HTTP untersuchen.
Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Mittel. **Dauer:** 45–90 Minuten, ohne Einrichtung, Downloads
und Cloud-Bereitstellung.

## Lernziele

- Eingabebeschränkungen und strukturierte Tool-Ausgaben deklarieren.
- Ausführungsfehler von JSON-RPC-Protokollfehlern unterscheiden.
- Neben einem Tool eine Ressource und einen Prompt bereitstellen.
- Einen Server mit dem aktuellen Protokoll ohne den veralteten Handshake debuggen.
- Eine kompatible Desktop-Host-Anwendung verbinden, ohne von generierten Toolkit-Dateien auszugehen.

## Voraussetzungen

Schließe [Lab 2](../lab2/README.md). Verwende CPython **3.13.17**, optional
debugpy **1.8.22**, und optional Inspector **2.18.0** mit Node.js **26.14.0 LTS**.
Alle Installations-/Ausführungsbefehle stehen in der [README des Wetterbeispiels](code/weather_mcp/README.md).

## Den Server untersuchen

Ein MCP- **Tool** führt eine Operation aus, eine **Ressource** stellt Daten bereit, die durch
einen URI identifiziert werden, und ein **Prompt** ist eine wiederverwendbare Nachrichtenvorlage. Ein Schema beschreibt
die Felder und Einschränkungen, die ein Client vor dem Aufruf eines Tools prüfen kann.

Öffne [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` ist die übergeordnete Serverklasse im SDK 2.x; sie ersetzt den Namen aus Version 1.x.
`FastMCP` Die `get_weather` akzeptiert einen begrenzten, nicht leeren
Standort und gibt ein Pydantic- `Weather` Modell zurück. Das SDK generiert sowohl Eingabe-
als auch Ausgabeschemas und erzeugt `structuredContent`.

Das Tool liefert deterministische Lehrdaten statt einer zufälligen Wettervorhersage.
Sein `source` Feld gibt an, dass das Ergebnis keine aktuellen Wetterdaten enthält. Leere oder nur aus Leerzeichen bestehende
Standorte führen zu Fehlern; ein Fehler wird nicht als erfolgreiche Zeichenfolge zurückgegeben.

Die `weather://guide` Ressource erläutert diese Einschränkung. Der `weather_report`
Prompt bittet das Modell, sie offenzulegen. Liste alle drei Funktionstypen mit Inspector auf; verwechsle eine Promptvorlage nicht mit einer Anweisung zur automatischen Ausführung eines
Tools.
Rufe ein Tool nicht automatisch auf.

## Ausführen und verbinden

Folge der [Einrichtung des Beispiels](code/weather_mcp/README.md#install-and-run).
Der Einstiegspunkt unterstützt `stdio`, `http`und den `streamable-http` Alias.
HTTP lauscht unter `http://127.0.0.1:3001/mcp`, mit expliziten Host/- und Origin-Prüfungen,
JSON-Antworten und zustandslosen Anfragen.

Füge in einem Toolkit Agent Builder mit aktuellem Protokoll diesen Endpunkt als benutzerdefinierten
Streamable-HTTP-MCP-Server hinzu und wähle eine verfügbare Modellbereitstellung aus. Frage:
`What does the Seattle weather fixture say, and is it a live forecast?`
Vergewissere dich, dass die Antwort die synthetischen Daten als solche ausweist.

Wenn du keine genehmigte Bereitstellung hast, überspringe Agent Builder und verwende
Inspector oder die automatisierten Tests unten. Das Beispiel enthält kein
automatisches Startprofil für Agent Builder.

## Debuggen und überprüfen

Verwende [die Einrichtung von Inspector aus dem Quellcode und die CLI-Befehle](../inspector/README.md).
Ermittle den Server und liste Tools,/Ressourcen/und Prompts auf, rufe `get_weather`auf, lies
`weather://guide`und rufe `weather_report` mit einem Standortargument ab.
Prüfe den strukturierten Tool-Inhalt und verfügbare Cache-Hinweise. Die
CLI von Inspector lässt möglicherweise den Wire-Envelope aus `resultType: "complete"`.
Für Seattle werden `temperature_c` 21, `condition` `Sunny`sowie ein `source`
erwartet, das das Ergebnis als Lehrbeispieldatensatz kennzeichnet. Dieselben Werte sind keine
Vorhersage für irgendeine Stadt.

Die [Debugging-Anleitung des Beispiels](code/weather_mcp/README.md#debug-and-test)
startet debugpy nur auf Loopback. Setze einen Haltepunkt in `get_weather`und verbinde
VS Code; rufe es dann über deinen Client auf. Dass ein Debugger-Prozess gestartet wird, ist kein
Beweis dafür, dass eine visuelle Host-Anwendung verbunden ist.

Führe in der Validierungsumgebung im Modulstammverzeichnis Folgendes aus:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Dies sind echte SDK-Routen und nicht bloße Aufrufe der Python-Funktion. Die Tests decken
aktuelle Metadaten und Routing-Header, Ressourcen/Prompts, ungültige Eingaben,
Fehler bei fehlenden Ressourcen `-32602`und unabhängige HTTP-Anfragen ohne
Initialisierung oder Sitzungs-ID ab.

## Prüfen und Fehler beheben

Warum sowohl ein Tool als auch eine Ressource bereitstellen? Das Tool liefert eine strukturierte
Beobachtung für einen Standort; die Ressource erklärt, wie sie zu interpretieren ist. Der
Prompt ist eine Vorlage und ruft das Tool nicht selbst auf. Ein leerer Standort ist
ein Fehler, keine Wettervorhersage.

Wenn der HTTP-Port belegt ist oder Inspector keine Verbindung herstellen kann, beende den anderen Listener
und überprüfe URL und Transport in der
[Fehlerbehebung des Beispiels](code/weather_mcp/README.md#troubleshooting).

Du hast alle drei Funktionstypen und ihre Grenzen kennengelernt. Kehre zurück zur
[vorherigen Lektion: Lab 2](../lab2/README.md)oder fahre fort mit
[Lab 4: Einen Entwicklungsworkflow automatisieren](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->