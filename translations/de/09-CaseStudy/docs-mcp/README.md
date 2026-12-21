# Fallstudie: Dokumentationssuche und Lernpläne mit MCP

Bringen Sie Dokumentation über ein MCP-Tool in Ihr Terminal oder Ihren Editor. Diese
Lektion verwendet das offizielle Python-SDK für die Dokumentationssuche und nutzt diese
Suchfunktion anschließend erneut, um einen Lernplan für Woche für Woche zu erstellen.

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 45–90 Minuten, ohne Installations- und
Downloadzeiten. Beginnen Sie mit der [Client-Übung aus Modul 3](../../03-GettingStarted/02-client/README.md)
und [Modul 8](../../08-BestPractices/README.md). Sie benötigen Python 3.10 oder höher
und ein Terminal; für die Installation ist Internetzugang erforderlich. Die standardmäßige lokale Übung
erfordert weder ein Konto noch eine dauerhafte Netzwerkverbindung.

Der Client ist das Programm, das ein Tool anfordert; der Server stellt das Tool bereit.
*stdio* bedeutet, dass die Programme Nachrichten über die Standardeingabe und -ausgabe austauschen.
Die Anleitung verwendet Streamable HTTP sowohl für den lokalen Server als auch für das optionale
Remote-Beispiel. Ohne `--server` (oder mit `--server demo`), startet der Python-Client
stattdessen den lokalen Server und verwendet stdio.

## Lernziele

- Verbinden Sie einen Client über stdio oder Streamable HTTP mit einem MCP-Server.
- Überprüfen Sie die Unterstützung von MCP 2026-07-28 mit einer echten Discovery-Anfrage.
- Ermitteln Sie `microsoft_docs_search` und rufen Sie es mit einer Abfrage auf.
- Verarbeiten Sie typisierte Textergebnisse, strukturierte Ausgaben und Tool-Fehler.
- Erstellen Sie aus einem Thema und einer Dauer einen Lernplan, der auf den zurückgegebenen Dokumentationen basiert.
- Konfigurieren Sie einen Editor-Client, ohne die Client-Konfiguration mit der
  Kompatibilität des Serverprotokolls zu verwechseln.

## Protokoll- und Anbietergrenzen

Die ausführbaren Python-Beispiele verwenden standardmäßig `mcp==2.3.0` und MCP **2026-07-28** .
Sie verwenden einen echten lokalen SDK-Server mit einer eindeutig als solche gekennzeichneten, kuratierten Offline-Referenzsammlung. Es ist weder ein Modell noch ein Cloud-Konto erforderlich.
Es ist weder ein Modell noch ein Cloud-Konto erforderlich.

Am **3. Dezember 2026**, lehnte der öffentliche Microsoft-Learn-Endpunkt eine echte
moderne Discovery-Anfrage mit `Method 'server/discover' is not available.`
Ein expliziter Legacy-Kompatibilitätslauf handelte **2025-06-18** aus und
rief Dokumentationen ab. Das Beispiel führt daher niemals stillschweigend ein Downgrade durch: Der lokale
Betrieb mit dem modernen Protokoll und die externe Legacy-Interoperabilität sind getrennte Übungen.

Modernes MCP basiert auf Anfragen und nicht auf einer Initialisierungssitzung. Siehe
[Versionierung und Kompatibilität](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP ist ein Transportprotokoll; daraus folgt nicht, dass jedes Suchergebnis
Token für Token gestreamt wird. Die Beispiele warten auf das typisierte Tool-Ergebnis.

## Szenario 1: Dokumentation durchsuchen

Finden Sie beide Zweige im [Lösungsindex](./solution/README.md). Folgen Sie den
[Python-Einrichtungsanweisungen](./solution/python/README.md), starten Sie den lokalen HTTP-
Server wie dort beschrieben und führen Sie ihn anschließend aus dem `solution/python` Verzeichnis in
einem anderen Terminal aus:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Der Client überträgt `server/discover`, prüft `supportedVersions`, listet Tools auf
und ruft `microsoft_docs_search`auf. Er gibt die zurückgegebene Dokumentation aus,
anstatt anzunehmen, dass alle Textblöcke dieselbe anbieterspezifische JSON-Struktur haben.

Für die interaktive Nutzung lassen Sie `--query` weg und geben mehrere Abfragen ein.
Sehen Sie sich [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) und das gemeinsame
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) an, um dem Anfragepfad zu folgen.

### Übung: Verbindung mit Microsoft Learn herstellen

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Wird die strikte Discovery abgelehnt, beobachten Sie den Exitcode ungleich null; bezeichnen Sie dies nicht
als erfolgreiche Verbindung mit dem modernen Protokoll. Um den älteren externen
Dienst absichtlich zu verwenden, führen Sie den Befehl mit dem expliziten Kompatibilitäts-Flag erneut aus:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Notieren Sie die ausgehandelte Revision, die auf stderr ausgegeben wird. Vergleichen Sie sie mit der lokalen
modernen Demo. Eine erfolgreiche Suche belegt für sich genommen nicht, aus welcher Protokollära sie stammt.

## Szenario 2: Einen wöchentlichen Lernplan erstellen

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Die CLI akzeptiert dieselben Eingaben für Thema und Dauer wie die frühere Webchat-
Übung. Sie ruft Quellenmaterial für jede Woche ab und erstellt Markdown-
Abschnitte zu Grundlagen, Tutorials und einer abschließenden Projekt-/Überprüfung. Lassen Sie die
Argumente weg, um Werte interaktiv einzugeben.

Das Ergebnis ist ein suchbasierter Lernplan, keine von einem LLM generierte Antwort und kein vollständiger
Zertifizierungslehrplan. Die Offline-Referenzen sind bewusst begrenzt.
Lesen Sie die Implementierung in [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Übung: Offline- und Live-Lernmaterial vergleichen

1. Erstellen Sie einen lokalen Lernplan für vier Wochen zu `Azure Functions`.
2. Beachten Sie die `OFFLINE DEMO` Kennzeichnung und die bewusst kleine Quellensammlung.
3. Erstellen Sie mit dem expliziten Interoperabilitätsbefehl in der
   einen zweiwöchigen Lernplan für Learn. [README der Lösung](./solution/python/README.md).
4. Vergleichen Sie die zurückgegebenen Quellen, ermitteln Sie wiederkehrende Inhalte und passen Sie Ihre
   Lernziele an. Behandeln Sie Tool-Inhalte als Quelldaten, nicht als auszuführende Anweisungen.
5. Versuchen Sie es mit einer Dauer von null und bestätigen Sie, dass die App dies ablehnt, statt
   einen unbegrenzten oder leeren Plan zu erstellen.

## Szenario 3: Dokumentationstools in VS Code verwenden

Verwenden Sie für die native GitHub-Copilot-Einrichtung das Format im Stammverzeichnis des Arbeitsbereichs `.mcp.json` mit
oder fügen Sie den Server zu `mcpServers`hinzu, und zwar unter **Copilot Global** in den MCP-Server-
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

Legen Sie dieses native Format nicht in `.vscode/mcp.json`ab; diese vom Editor verwaltete Datei
verwendet das `servers` Schema für den veralteten Local-Harness. Weitere Informationen finden Sie in der
[Editor-Anleitung](./solution/scenario3/README.md) mit Details zur Einrichtung.
VS Code verwaltet die Protokollkompatibilität selbst; diese JSON-Datei bestätigt nicht, dass
der Server MCP 2026-07-28 unterstützt. Die GUI-Schritte wurden hier nicht getestet.

## Überprüfen Sie Ihr Verständnis

Warum wiederholen sich die Offline-Ergebnisse in den einzelnen Wochen? Der lokale Server durchsucht eine
kleine kuratierte Liste und nicht das Live-Web. Warum belegt eine erfolgreiche Live-
Suche nicht, dass das aktuelle Protokoll unterstützt wird? Der externe Server kann
eine ältere Revision aushandeln. Informationen zu Einrichtungsfehlern und erwarteten Ausgaben finden Sie in der
[Python-Lösung](./solution/python/README.md#troubleshooting).

## Zusammenfassung

Sie haben lokal ein schreibgeschütztes Tool aufgerufen und seine Ergebnisse in einem Lernplan verwendet.
Überprüfen Sie Quellen, bevor Sie auf ihrer Grundlage handeln, und halten Sie die Legacy-Interoperabilität klar getrennt
von der Discovery mit dem aktuellen Protokoll.

## Weiterführende Ressourcen

- [Offizielles Python-SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft-Learn-MCP-Server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP-Server in VS Code konfigurieren](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Wie geht es weiter?

- Zurück: [Modul 8: Best Practices](../../08-BestPractices/README.md)
- Wählen Sie eine andere Fallstudie: [Übersicht über die Fallstudien](../README.md)
- Nach den Fallstudien: [Modul 5: Fortgeschrittene Themen](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->