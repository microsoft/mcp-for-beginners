# Dokumentationssuche und Lernpläne mit MCP

Verwenden Sie das offizielle MCP-Python-SDK, um Dokumentationen zu durchsuchen und einen
wochenweisen Lernplan zu erstellen. Beide Befehlszeilenszenarien laufen standardmäßig auf einem echten lokalen
MCP-Server, ohne dass nach der Installation Anmeldedaten oder Netzwerkzugriff erforderlich sind.
Dieselben Clients unterstützen entfernte Streamable-HTTP-Endpunkte.

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese Lösung unterstützt den [Dokumentationsanwendungsfall](../../README.md), eine
mittelschwere Übung mit einer geschätzten Dauer von 45–90 Minuten, exklusive Einrichtung. Schließen Sie zuerst
die [Einführung in den Client](../../../../03-GettingStarted/02-client/README.md)
ab. Der Client fordert eine Suche an; der lokale Server stellt eine kleine, kuratierte Auswahl an Referenzen bereit. Die folgende Anleitung stellt eine Verbindung zum lokalen Server
her
über Streamable HTTP mit `--server`. Ohne `--server` (oder mit
`--server demo`)startet der Client den lokalen Server und kommuniziert über die
Standardeingabe und -ausgabe (stdio) .

## Voraussetzungen und Installation

Verwenden Sie Python 3.10 oder höher. Dieses Beispiel wurde mit Python 3.13.17 getestet und
`mcp==2.3.0`. Führen Sie in diesem Verzeichnis Folgendes aus:

```shell
python -m venv .venv
```

Aktivieren Sie die Umgebung:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Es sind weder ein Azure-OpenAI-Modell noch Azure-Anmeldedaten oder eine kostenpflichtige Bereitstellung erforderlich.

## Den Offline-Server starten

Starten Sie die Demo in diesem Verzeichnis in einem aktivierten Terminal auf der Loopback-Schnittstelle:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Lassen Sie den Server für die Übungen laufen und führen Sie die folgenden Client-Befehle in einem
zweiten aktivierten Terminal im selben Verzeichnis aus. Beenden Sie den Server anschließend mit Strg+C.
Die Loopback-Schnittstelle akzeptiert nur Verbindungen von Ihrem Computer; diese Demo
verwendet keine Authentifizierung und ist keine Produktionsbereitstellung.

## Szenario 1: Dokumentationen durchsuchen

Führen Sie eine interaktive Suche aus:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Geben Sie `Azure Functions`, `Key Vault`ein oder `MCP`; geben Sie `exit` oder `quit` zum Beenden ein.
Für eine reproduzierbare Einzelabfrage:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Der `demo_server.py` Server stellt das `microsoft_docs_search` Tool mit
`MCPServer`bereit. Es durchsucht eine kleine, kuratierte Referenzsammlung und kennzeichnet
jede Antwort `OFFLINE DEMO`. Es wird nicht vorgetäuscht, dass aktuelle Learn-Inhalte abgerufen werden.
Für ein nicht gefundenes Thema wird ausdrücklich die Meldung „Keine lokalen Referenzen gefunden“ ausgegeben.
Beim Befehl für eine Einzelabfrage erwarten Sie `MCP 2026-07-28: server discovery verified.`
und ein `OFFLINE DEMO` Ergebnis mit der URL zur Azure-Functions-Übersicht.

## Szenario 2: Einen Lernplan erstellen

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Lassen Sie die Argumente weg, um Thema und Dauer interaktiv einzugeben. Die Dauer ist
auf 1–12 Wochen begrenzt, um entfernte Anfragen einzuschränken. Der Client sucht nach
Grundlagen in Woche 1, Tutorials in den mittleren Wochen und einer Projektüberprüfung/in
der letzten Woche. Ein einwöchiger Plan beginnt mit den Grundlagen.

Die Ausgabe umfasst einen Abschnitt pro Woche und die Dokumentationsinhalte des Tools,
einschließlich aller Quell-URLs. Es handelt sich um einen deterministischen, suchbasierten Plan, **nicht**
um eine von einem LLM generierte Antwort oder einen geprüften Zertifizierungslehrplan. Ergebnisse können sich
zwischen Wochen überschneiden; die Offline-Demo verfügt absichtlich nur über wenige Referenzen. Prüfen Sie die
Quellen und passen Sie die Übungen an Ihre Lernziele an.
Prüfen Sie beim obigen Befehl, ob `# Study plan: Azure Functions` sowie Abschnitte
`## Week 1` bis `## Week 4`ausgegeben werden. Ein Wert von null Wochen wird vor dem Verbindungsaufbau abgewiesen.

## Fehlerbehebung

- **`No module named mcp`:** Aktivieren Sie die virtuelle Umgebung und führen Sie die
  obigen Installationsbefehle mit derselben `python` ausführbaren Datei erneut aus.
- **Die Aktivierung ist in PowerShell blockiert:** Führen Sie den
  Interpreter der virtuellen Umgebung direkt aus, und verwenden Sie `-m pip` für die Installation sowie für die Server-
  und Client-Befehle oben anstelle von `python` . `.\.venv\Scripts\python.exe`.
- **Keine lokalen Referenzen gefunden:** Versuchen Sie es mit `Azure Functions`, `Key Vault`oder `MCP`.
  Die Offline-Demo durchsucht keine beliebigen Themen.
- **Die Remote-Erkennung schlägt fehl:** Prüfen Sie die URL und die unterstützte Revision des Anbieters.
  Verwenden Sie `--legacy-server` nur bewusst für einen älteren Endpunkt; dies
  belegt keine Unterstützung des aktuellen Protokolls.
- **Das Suchtool fehlt:** Vergewissern Sie sich, dass der ausgewählte Server
  `microsoft_docs_search`bereitstellt; nicht jeder MCP-Server bietet dieses Tool an.
- **Die lokale stdio-Erkennung läuft in eine Zeitüberschreitung:** Unter Windows mit Python 3.13.14 und
  `mcp==2.3.0`kam es bei der Standard-Demo während `server/discover` in einer
  Umgebung zu einer Zeitüberschreitung. Durch Setzen von `$env:PYTHONUNBUFFERED = "1"` in PowerShell konnten einige stdio-Aufrufe in dieser Umgebung erfolgreich ausgeführt werden, aber nicht alle
  Zeitüberschreitungen wurden dadurch verhindert. Verwenden Sie stattdessen den
  Loopback-HTTP-Server [Loopback-HTTP-Server](#start-the-offline-server) ,
  falls ein Aufruf weiterhin fehlschlägt. Die Ergebnisse können sich je nach Konfiguration unterscheiden.

## Moderne Remote-Server

Wählen Sie Ihren eigenen modernen Endpunkt mit `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Der [Offline-Server](#start-the-offline-server) oben ist ein Beispiel. Lassen Sie ihn an
die Loopback-Schnittstelle gebunden; er verwendet keine Authentifizierung.

Der Client verwendet ausdrücklich **MCP 2026-07-28** . Er überträgt `server/discover`,
die gültige Revision des Servers, übernimmt dieses Ergebnis, listet die Tools auf und `supportedVersions`ruft dann
auf. Der Datumsmodus des SDK kann die Erkennung bereits lokal initialisieren, daher ist die explizite `microsoft_docs_search`Angabe
wichtig, wenn Sie einen Server überprüfen. `send_discover` wichtig, wenn Sie einen Server überprüfen.
Es gibt keinen modernen `initialize` Handshake. Das SDK stellt Metadaten für jede Anfrage
und HTTP-Routing-Header bereit, darunter `Mcp-Method` und `Mcp-Name` für Tool-Aufrufe.

Eine abgewiesene Erkennung führt zu einem Prozessende mit einem Fehlercode ungleich null. Der Client führt niemals
automatisch ein Downgrade durch. Es wird nicht angenommen, dass Textinhalte JSON sind; Ergebnisse, die nur strukturierte Daten enthalten,
werden serialisiert, und Toolfehler, leere Ergebnisse sowie nicht unterstützte Inhalte, die nicht aus Text bestehen,
führen ausdrücklich zu einem Fehler, statt als erfolgreicher Lernplan ausgegeben zu werden.

## Microsoft Learn: Explizite Legacy-Interoperabilität

Am **3. Dezember 2026**, lieferte eine echte SDK-Anfrage an
`https://learn.microsoft.com/api/mcp` das Ergebnis
`Method 'server/discover' is not available.` Die Live-Suche und ein zweiwöchiger Plan
waren nur mit expliziter Legacy-Interoperabilität erfolgreich; ausgehandelt wurde **2025-06-18**.
. Dies ist kein Beleg dafür, dass der externe Dienst MCP 2026-07-28 unterstützt.

Die [Wire-Beobachtungen vom 5. Dezember](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
halten den modernen Erkennungsfehler sowie einen separaten Legacy-Handshake mit Katalog/und Toolauflistung fest.
Dabei wurde erneut 2025-06-18 beobachtet, ohne ein Tool aufzurufen. Diese datierten
Aufzeichnungen ergänzen die Beobachtung vom 3. Dezember, ersetzen sie jedoch nicht.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Dies sind schreibgeschützte Netzwerkaufrufe. `--legacy-server` gibt die tatsächlich ausgehandelte
Revision auf stderr aus und erfordert einen ausdrücklich ausgewählten Endpunkt. Verwenden Sie es nur, wenn
Sie einen älteren externen Server testen möchten, nicht um moderne Unterstützung zu bestätigen.
Wenn der Anbieter ein Upgrade durchführt, entfernen Sie das Flag und führen Sie die strikte Erkennungsprüfung erneut aus.
Für diese Learn-Abfragen sind weder ein API-Schlüssel noch ein Azure-Konto erforderlich.

## Reproduzierbare Offline-Validierung

Führen Sie nach der Installation der Anforderungen dieses Beispiels im Stammverzeichnis des Repositorys Folgendes aus:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Die Tests starten echte `MCPServer` Instanzen, verwenden das installierte `Client`und
speisen ausschließlich Ausgaben des Dokumentationsanbieters ein. HTTP-Tests untersuchen tatsächlich über Loopback gesendete
Anfragen: Erkennung, Toolauflistung,/Aufrufe, Versionsmetadaten,
`Mcp-Method`, `Mcp-Name`sowie das Fehlen eines Initialisierungs-Handshake oder eines Sitzungsheaders. Außerdem testen sie CLI-Unterprozesse, den stdio-Standard, wöchentliche
Inhalte, Eingabegrenzen und die Weitergabe von Fehlern. Es werden keine Clouddienste kontaktiert.
Inhalte, Eingabegrenzen und die Weitergabe von Fehlern. Es werden keine Clouddienste kontaktiert.

Die Offline-Tests belegen nicht, dass VS Code, authentifizierte Anbieter oder
Cloudbereitstellungen von Drittanbietern die Zielrevision unterstützen.

## Szenario 3: Dokumentation im Editor

Informationen zur nativen Copilot-Einrichtung finden Sie im `mcpServers` Beispiel in der
[Anleitung zur Verwendung im Editor](../scenario3/README.md). Die zugehörige
[Konfigurationsdatei](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) verwendet das vom Editor verwaltete `servers`
Format ausschließlich aus Gründen der Kompatibilität mit bestehenden lokalen Harnesses; verwenden Sie es nicht als native
Konfiguration im Arbeitsbereichsstammverzeichnis `.mcp.json`. VS Code übernimmt die Protokollkompatibilität selbst, daher
bestätigt die Konfiguration allein nicht die Unterstützung der Zielrevision.

## Quellen

- [Offizielles Python-SDK, Version 2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Clientimplementierung](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementierung der Sitzungserkennung](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP-Versionierung 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft-Learn-MCP-Server](https://github.com/MicrosoftDocs/mcp)

## Wie geht es weiter?

Kehren Sie zur [Fallstudie](../../README.md#check-your-understanding) zurück, um
lokale und entfernte Suchen zu vergleichen, oder probieren Sie den optionalen [VS-Code-Zweig aus.](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->