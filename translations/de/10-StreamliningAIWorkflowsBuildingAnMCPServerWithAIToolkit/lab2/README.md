# Lab 2: Einen Browser-Agenten mit modernen MCP-Tools verbinden

Erstellen Sie einen Browser-Automatisierungsagenten, der Tools entdeckt, eine Seite mit
Playwright navigiert und optional Tool-Ergebnisse an ein Microsoft-Foundry-Modell sendet.
Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Mittel. **Dauer:** 45–90 Minuten, ohne Einrichtung, Downloads
und Cloud-Bereitstellung.

## Lernziele

- Unterscheiden Sie zwischen Agent-Host, MCP-Client, Server und API des Modellanbieters.
- Serverfunktionen ohne den veralteten Initialisierungs-Handshake ermitteln.
- Eine Seite navigieren und sichtbare Inhalte mit einem echten Headless-Browser extrahieren.
- Typisierte MCP-Tool-Schemas und Ergebnisse in Nachrichten für den Modellanbieter umwandeln.
- Berechtigungen, Kosten und Tool-Aufruf-Schleifen begrenzen.

## Voraussetzungen

Schließen Sie [Lab 1](../lab1/README.md)ab und installieren Sie dann CPython **3.13.17**.
Im Beispiel sind die Versionen von MCP SDK festgelegt auf **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
und optional debugpy auf **1.8.22**. Installationsbefehle, beide Transports und Tests
finden Sie im [ausführbaren Beispiel](code/README.md).

## So funktioniert das Browser-Tool

Der [Browser-Server](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) verwendet Python SDK und kapselt
Playwrights Chromium-API. Playwright steuert einen Browser über Python. Das
einzige Tool des Servers, `inspect_lesson_page`lädt über Playwright-Anfrageabfang eine mitgelieferte Seite
; alle anderen Browseranfragen werden
abgebrochen. Es sind weder ein Konto noch Website-Scraping, Datei-Uploads oder Änderungen an einer echten Website
erforderlich. Dies ist bewusst ein eingeschränkter Browseradapter und kein Ersatz
für jedes Tool im externen Playwright-MCP-Projekt.

## Agenten ausführen und untersuchen

1. Folgen Sie [der Beispiel-Einrichtung](code/README.md#install-and-run) und führen Sie `agent.py`
   ohne `--model`.
2. Suchen Sie `MCP 2026-07-28` und `"resultType": "complete"` in der Ausgabe.
   Das strukturierte Ergebnis hat den Titel `MCP browser lesson` und drei
   Überschriften: `Browser automation with MCP`, `Discover`, und `Inspect`.
3. Vergleichen Sie den zurückgegebenen Text mit [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Ändern Sie den
   Text in Ihrer lokalen Kopie, führen Sie den Agenten erneut aus und beobachten Sie die geänderte Ausgabe.
   Stellen Sie anschließend den ursprünglichen Text wieder her.

Öffnen Sie [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Die Verbindung legt fest
`mode="2026-07-28"` und sendet `client.session.send_discover("2026-07-28")`
explizit, validiert und übernimmt anschließend die Antwort. Ein zwischengespeichertes oder synthetisches
Ermittlungsergebnis ist kein ausreichender Nachweis für eine Serverantwort.
Das SDK versieht jede Anfrage mit der Protokollversion und den Clientfunktionen;
es gibt keinen Initialisierungs-Handshake und keine implizite Protokollsitzung.

Die Modellintegration listet Tools auf und übergibt jedes `input_schema` an den Anbieter,
protokolliert IDs von Assistant-Tool-Aufrufen, ruft das ausgewählte Tool auf und gibt dann das
vollständige strukturierte Ergebnis in einer passenden Tool-Nachricht zurück. Unbekannte Tools und
fehlerhafte Argumente führen zu einem expliziten Fehler. Acht Modellrunden begrenzen die Schleife.

## Mit einem Modell oder visuellen Host verbinden

Der [optionale Modellpfad](code/README.md#optional-microsoft-foundry-inference)
verwendet Azure OpenAI in der API von Microsoft Foundry Models. `/openai/v1/` Geben Sie Ihren
eigenen Bereitstellungsnamen über `AZURE_OPENAI_DEPLOYMENT`an. Bei Ausführung mit `--model`
aktivieren Sie Inferenzkosten; die Standardausführung verursacht keine.

Für einen visuellen Desktop-Host starten Sie `browser_server.py http` und fügen Sie einen benutzerdefinierten
Streamable-HTTP-Server unter `http://127.0.0.1:3001/mcp`hinzu. Verwenden Sie
[Inspector 2.18.0](../inspector/README.md) oder eine Toolkit-Version, die
das aktuelle Protokoll unterstützt. Wählen Sie nicht einfach jedes Tool aus einem externen Katalog aus,
nur damit eine Verbindung funktioniert. Überprüfen Sie die Ermittlung und aktivieren Sie nur das für
diese Übung benötigte Tool.

Wenn der Host weiterhin `initialize`sendet, weist dies nicht den aktuellen
Protokollpfad dieser Übung nach. Verwenden Sie den festgelegten Python-Client, statt unbemerkt ein Downgrade vorzunehmen.
Auf Foundry gehostete Remote-Agents können nicht auf diesen Loopback-Endpunkt zugreifen.

## Testen und reflektieren

Verwenden Sie im Modulverzeichnis den [vollständigen Testbefehl](../README.md#install-and-test-the-complete-module).
Der Browsertest führt echtes Chromium mit der mitgelieferten Fixture aus; die Anbietertests
verwenden das echte OpenAI SDK mit typisierten HTTP-Antworten und realem MCP-Tool-Routing.
Es werden keine Cloud-Anmeldedaten verwendet.

Erläutern Sie, welche Grenze verhindert, dass Seiteninhalte zu Anweisungen werden,
warum dieses Tool keinen beliebigen URL-Parameter hat und wie sich die
`resultType`/`structuredContent` Felder von Chatnachrichten des Anbieters unterscheiden.

**Überprüfung:** Das Modell erhält Seitentext als nicht vertrauenswürdige Tool-Daten, während der
Server die Navigation auf seine mitgelieferte Seite beschränkt. Das MCP-Ergebnis beschreibt den
Tool-Aufruf; die Anbieternachrichten enthalten die Unterhaltung und die Tool-Antwort.
Modellanweisungen allein bilden keine Durchsetzungsgrenze.

Falls Chromium fehlt, führen Sie den Browser-Installationsbefehl in der Beispielumgebung erneut aus.
Bei Verbindungs- oder Anbieterfehlern lesen Sie die
[Fehlerbehebung im Beispiel](code/README.md#troubleshooting).

Sie haben einen Server entdeckt und eine eingeschränkte Seite untersucht. Kehren Sie zurück zu
der [vorherigen Lektion: Lab 1](../lab1/README.md)oder fahren Sie fort mit
[Lab 3: Einen Wetterserver erstellen und debuggen](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->