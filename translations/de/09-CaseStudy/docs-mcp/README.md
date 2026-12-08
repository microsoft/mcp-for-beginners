# Fallstudie: Dokumentationssuche und Lernpläne mit MCP

Binde Dokumentation über ein MCP-Tool in dein Terminal oder deinen Editor ein. Diese
Lektion verwendet das offizielle Python-SDK für die Dokumentationssuche und nutzt diese
Suchfunktion anschließend, um einen Lernplan für jede Woche zu erstellen.

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 45–90 Minuten, Installationszeit und
Downloads nicht eingerechnet. Beginne mit der [Client-Übung aus Modul 3](../../03-GettingStarted/02-client/README.md)
und [Modul 8](../../08-BestPractices/README.md). Du benötigst Python 3.10 oder höher
und ein Terminal; für die Installation ist ein Internetzugang erforderlich. Für die standardmäßige lokale Übung
brauchst du weder ein Konto noch eine dauerhafte Netzwerkverbindung.

Der Client ist das Programm, das ein Tool anfordert; der Server stellt das Tool bereit.
*stdio* bedeutet, dass die Programme Nachrichten über die Standardeingabe und -ausgabe austauschen.
Die Anleitung verwendet sowohl für den lokalen Server als auch für das optionale
Ohne `--server` (oder mit `--server demo`), startet der Python-Client
den lokalen Server und verwendet stattdessen stdio.

## Lernziele

- Einen Client über stdio oder Streamable HTTP mit einem MCP-Server verbinden.
- Die Unterstützung von MCP 2026-07-28 mit einer echten Discovery-Anfrage überprüfen.
- Entdecken und aufrufen `microsoft_docs_search` mit einer Abfrage.
- Typisierte Textergebnisse, strukturierte Ausgaben und Tool-Fehler verarbeiten.
- Aus einem Thema und einer Dauer einen Lernplan erstellen, der sich auf die zurückgegebene Dokumentation stützt.
- Einen Editor-Client konfigurieren, ohne die Client-Konfiguration mit der
  Kompatibilität des Serverprotokolls zu verwechseln.

## Protokoll- und Anbietergrenzen

Die ausführbaren Python-Beispiele verwenden `mcp==2.3.0` und standardmäßig MCP **2026-07-28** .
Sie verwenden einen echten lokalen SDK-Server mit einer klar gekennzeichneten, kuratierten Offline-
Referenzsammlung. Ein Modell oder Cloud-Konto ist nicht erforderlich.

Am **3. Dezember 2026**, wies der öffentliche Microsoft-Learn-Endpunkt eine echte
moderne Discovery-Anfrage mit `Method 'server/discover' is not available.`
Ein expliziter Lauf im Legacy-Kompatibilitätsmodus handelte **2025-06-18** aus und rief erfolgreich
Dokumentation ab. Das Beispiel stuft daher niemals stillschweigend zurück: Der lokale
Betrieb mit der modernen Version und die externe Legacy-Interoperabilität sind getrennte Übungen.

Modernes MCP basiert auf Anfragen, nicht auf einer Initialisierungssitzung. Siehe
[Versionierung und Kompatibilität](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP ist ein Transport; das bedeutet nicht, dass jedes Suchergebnis
Token für Token übertragen wird. Die Beispiele warten auf das typisierte Tool-Ergebnis.

## Szenario 1: Dokumentation durchsuchen

Finde beide Verzweigungen im [Lösungsindex](./solution/README.md). Folge den
[Python-Einrichtungsanweisungen](./solution/python/README.md), starte den dort beschriebenen lokalen HTTP-
Server und führe ihn von dem `solution/python` Verzeichnis aus, in
einem anderen Terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Der Client überträgt `server/discover`, prüft `supportedVersions`, listet Tools auf
und ruft `microsoft_docs_search`auf. Er gibt die zurückgegebene Dokumentation aus, anstatt
anzunehmen, dass alle Textblöcke dieselbe anbieterspezifische JSON-Struktur haben.

Für die interaktive Verwendung lässt du `--query` weg und gibst mehrere Suchanfragen ein.
Sieh dir [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) und das gemeinsame
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) an, um den Anfragepfad nachzuvollziehen.

### Übung: Mit Microsoft Learn verbinden

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Wird die strikte Discovery abgelehnt, beachte den Exitcode ungleich null; bezeichne dies nicht
als erfolgreiche Verbindung mit der modernen Version. Um den älteren externen
Dienst bewusst zu verwenden, führe den Befehl mit dem expliziten Kompatibilitäts-Flag erneut aus:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Notiere die ausgegebene ausgehandelte Revision. Vergleiche sie mit der lokalen
modernen Demo. Eine erfolgreiche Suche belegt für sich genommen nicht, aus welcher Protokollära sie stammt.

## Szenario 2: Einen wöchentlichen Lernplan erstellen

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Die CLI akzeptiert dieselben Themen- und Dauerangaben wie die frühere Webchat-
Übung. Für jede Woche ruft sie Quellenmaterial ab und erstellt Markdown-
Abschnitte zu Grundlagen, Tutorials und einer abschließenden Projekt-/besprechung. Lass die
Argumente weg, um Werte interaktiv einzugeben.

Die Ausgabe ist ein suchbasierter Lernplan, keine von einem LLM generierte Antwort und kein vollständiger
Zertifizierungslehrplan. Die Offline-Referenzen sind bewusst begrenzt.
Lies die Implementierung in [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Übung: Offline- und Live-Lernmaterial vergleichen

1. Erstelle einen lokalen Lernplan für vier Wochen zu `Azure Functions`.
2. Beachte die `OFFLINE DEMO` Kennzeichnung und die bewusst kleine Quellensammlung.
3. Erstelle mit dem expliziten Interoperabilitätsbefehl in der
   einen zweiwöchigen Lernplan für Learn [README der Lösung](./solution/python/README.md).
4. Vergleiche die zurückgegebenen Quellen, identifiziere wiederholte Inhalte und passe deine
   Lernziele an. Behandle Tool-Inhalte als Quelldaten, nicht als auszuführende Anweisungen.
5. Probiere eine Dauer von null aus und bestätige, dass die App sie zurückweist, statt
   einen unbegrenzten oder leeren Lernplan zu erstellen.

## Szenario 3: Dokumentationstools in VS Code verwenden

Für die native Einrichtung von GitHub Copilot verwende das `.mcp.json` Format im Stammverzeichnis des Arbeitsbereichs
mit `mcpServers`oder füge den Server hinzu zu **Copilot Global** über die MCP-Server-
Anpassungen in VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Platziere dieses native Format nicht in `.vscode/mcp.json`; diese vom Editor verwaltete Datei
verwendet das `servers` Schema für das veraltete Local-Harness. Details zur Einrichtung findest du in der
[Anleitung für den Editor](./solution/scenario3/README.md) .
VS Code verwaltet die Protokollkompatibilität selbst; dieses JSON bestätigt nicht, dass
der Server MCP 2026-07-28 unterstützt. Die GUI-Schritte wurden hier nicht getestet.

## Überprüfe dein Verständnis

Warum wiederholen sich die Offline-Ergebnisse über mehrere Wochen? Der lokale Server durchsucht eine
kleine kuratierte Liste; er durchsucht nicht das Live-Web. Warum belegt eine erfolgreiche Live-
Suche nicht, dass das aktuelle Protokoll unterstützt wird? Der externe Server kann
eine ältere Revision aushandeln. Informationen zu Einrichtungsfehlern und erwarteten Ausgaben findest du in der
[Python-Lösung](./solution/python/README.md#troubleshooting).

## Zusammenfassung

Du hast lokal ein schreibgeschütztes Tool aufgerufen und seine Ergebnisse in einem Lernplan verwendet.
Überprüfe Quellen, bevor du auf ihrer Grundlage handelst, und unterscheide die Legacy-Interoperabilität klar
von der Discovery mit dem aktuellen Protokoll.

## Weitere Ressourcen

- [Offizielles Python-SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft-Learn-MCP-Server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP-Server in VS Code konfigurieren](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Wie geht es weiter?

- Zurück: [Modul 8: Bewährte Verfahren](../../08-BestPractices/README.md)
- Weitere Fallstudie auswählen: [Übersicht der Fallstudien](../README.md)
- Nach den Fallstudien: [Modul 5: Fortgeschrittene Themen](../../05-AdvancedTopics/README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->