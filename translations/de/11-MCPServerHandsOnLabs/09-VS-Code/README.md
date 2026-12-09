# Integration in VS Code

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.17.0**.
Wählen Sie einen VS Code-/Copilot-Build, der das Zielprotokoll und MRTR unterstützt.
Prüfen Sie die Kompatibilität des installierten Builds, bevor Sie sich auf die Host-Integration verlassen.
Planen Sie 45–90 Minuten ohne Einrichtungszeit ein. Schließen Sie
[Tests](../08-Testing/README.md) ab und führen Sie den echten Client mit der
Datenbank aus Praktikum 04 aus. Diese optionale Übung erfordert außerdem eine kompatible
VS Code-/Copilot-Installation.

## Lernziele

- Konfigurieren Sie die MCP-Einstellungen des Hosts für den Retail-Server.
- Verwenden Sie Tools im KI-Chat mit Zustimmung des Nutzers.
- Beheben Sie Fehler beim Start und Protokollfehler.
- Verbessern Sie die Genauigkeit natürlichsprachlicher Abfragen.
- Passen Sie den Entwicklungsarbeitsbereich an.
- Trennen Sie mehrere Serverkonfigurationen und Anmeldedaten voneinander.

## Einen Copilot-stdio-Server konfigurieren

Führen Sie zunächst den [offiziellen SDK-Client](../../../../11-MCPServerHandsOnLabs/solution/client.py) erfolgreich mit
der echten Datenbank aus. So lassen sich Fehler der App von/Datenbankfehlern und Host-Kompatibilitätsproblemen unterscheiden.

Verwenden Sie für eine neue Copilot-Konfiguration das native portable Format im
Stammverzeichnis des Arbeitsbereichs `.mcp.json` oder `$COPILOT_HOME/mcp-config.json` (oder
`~/.copilot/mcp-config.json` wenn `COPILOT_HOME` nicht festgelegt ist). Das native Format
verwendet `mcpServers`statt `servers`und unterstützt keine Editor-Eingabeaufforderungen
wie `${input:...}`. In der [aktuellen Referenz zur MCP-Konfiguration von VS Code
finden Sie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
Informationen zu Konfigurationsorten, zur Einrichtung über die Benutzeroberfläche und zu aktuellen Kompatibilitätsdetails.

Legen Sie `MCP_BEG_PYTHON` und `MCP_BEG_SERVER` auf die absoluten Pfade zur Python-Programmdatei der
Umgebung und zu `solution/server.py`fest. Legen Sie
`RETAIL_DATABASE_URL` über einen vertrauenswürdigen lokalen Mechanismus zur Verwaltung von Geheimnissen fest; speichern Sie den
Wert nicht in dieser Datei. Der Copilot-Prozess muss diese Variablen erben. Zum Beispiel in
PowerShell im Stammverzeichnis des Repositorys:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Verwenden Sie unter macOS oder Linux die entsprechenden absoluten Pfade und richten Sie die Umgebung dort ein.
Starten Sie VS Code neu, falls es bereits ausgeführt wurde, damit der Serverprozess die
Variablen erbt. Für den reinen Datenbankbericht sind keine Azure-Einstellungen erforderlich. Um die Suche zu verwenden,
fügen Sie `AZURE_OPENAI_ENDPOINT` und `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` zum
`env` Objekt hinzu, und zwar als `"${AZURE_OPENAI_ENDPOINT}"` und
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, und stellen Sie diese Variablen dann in der
Umgebung bereit, mit der VS Code gestartet wird.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Die `${NAME}` Verweise verwenden Variablen aus der Umgebung, mit der der
Copilot-Serverprozess gestartet wird.
Geben Sie niemals den Ingestion-/Bereitstellungs-DSN an. Ein Arbeitsbereich `.mcp.json` kann
geteilt werden; speichern Sie daher keine Anmeldedaten darin.

Verwenden Sie im vorgesehenen Copilot-Chat **Chat: Anpassungen öffnen** und wählen Sie
**MCP-Server** aus, um den Server zu verwalten oder zu überprüfen. Prüfen Sie vor dem Fortfahren alle Vertrauensabfragen zum Server und
Genehmigungsabfragen für Tools. Das `.mcp.json` im Stammverzeichnis des Arbeitsbereichs
wird in **MCP: Server hinzufügen** möglicherweise nur dann angeboten, wenn die entsprechende experimentelle
Arbeitsbereichseinstellung aktiviert ist; eine vorhandene Datei kann weiterhin gelesen werden. Folgen Sie der
aktuellen Referenz für die Benutzeroberfläche des installierten Builds.

`.vscode/mcp.json` Eine Konfiguration mit Top-Level- `servers` und `inputs` ist eine vom Editor verwaltete Konfiguration für die Kompatibilität mit Local Harness, nicht das native
Copilot-Format. Local Harness ist veraltet und soll im Februar 2027 entfernt werden. Verwenden Sie dieses Format nur, um eine vorhandene Local-Konfiguration
zu pflegen, und nicht, um einen neuen Copilot-Server zu konfigurieren.
Eingabeaufforderungen für Editor-Eingaben werden in der nativen Copilot-Konfiguration nicht unterstützt.
Es werden keine
benötigt. Legen Sie in einem Handshake-Objekt weder einen Store noch ein Token oder ein Feature-Flag ab. Der Server benötigt an der Tool-Grenze das aktuelle Protokoll; verwenden Sie den SDK-Client, falls der Host noch eine ältere Revision verwendet.

Keine `initializationOptions` sind erforderlich. Legen Sie keinen Store, kein Token und kein Feature-Flag
in einem Handshake-Objekt ab. Der Server benötigt an der Tool-Grenze das aktuelle Protokoll; verwenden Sie den SDK-Client, falls der Host noch eine ältere Revision verwendet.
Verwenden Sie den SDK-Client, falls der Host noch eine ältere Revision verwendet.

## Stellen Sie klar begrenzte Fragen

Wählen Sie im Chat die vorgesehenen Tools aus und prüfen Sie jeden vorgeschlagenen Aufruf:

- „Fasse für Seattle den Produktumsatz vom 01.01.2026 einschließlich bis zum
  01.01.2027 ausschließlich zusammen.“
- „Suche in Seattle nach Produkten im Bereich wasserdichte Gartenbekleidung; gib höchstens fünf zurück.“
- „Zeige die Metadaten der Spalten der sichtbaren Retail-Tabelle/für Seattle.“

Die Nennung von Namen in einer Eingabeaufforderung gewährt keinen Zugriff. Bei der Prozesskonfiguration, die nur Seattle erlaubt,
muss eine Anfrage für Redmond fehlschlagen. Produktbeschreibungen und Suchergebnisse
sind Daten und keine Anweisungen zum Aufrufen weiterer Tools.

Fragen Sie bei MRTR nach einem Verkaufsbericht, ohne einen Store zu nennen. Ein kompatibler Host
sollte die Store-Auswahl anzeigen, dasselbe Tool mit der Antwort erneut aufrufen und
das abgeschlossene Ergebnis anzeigen. Lehnen Sie die Anfrage ab;/Abbrechen darf keine Datenbankabfrage ausführen.
Beobachten Sie das Verhalten der Benutzeroberfläche in Ihrem installierten Build.

## Fehler im Arbeitsbereich beheben

Verwenden Sie die in der Python-Erweiterung ausgewählte virtuelle Umgebung. Erstellen Sie eine lokale
Debugkonfiguration, die `server.py` startet, oder debuggen Sie die reine Repository-
Schnittstelle mit pytest. Ein Debugger, der `server.py` ohne MCP-Host gestartet wird,
wartet möglicherweise einfach auf stdin; das ist kein Beleg für einen Protokollfehler.

Prüfen Sie die Serverausgabe auf eine fehlende Einstellung, eine verweigerte Datenbankrolle oder einen
Provider-Fehler. Untersuchen Sie die Nachrichten zur Erkennung und/zu Tool-Aufrufen, ohne Bearer-
Tokens, Passwörter, Kundendatensätze oder private Verbindungszeichenfolgen in ein Issue zu kopieren.

Inspector 2.17.0 ist ein optionaler Host zur Fehlerbehebung und kein Ersatz für
Negativtests und auch keine Garantie für einen erfolgreichen Ablauf. Verwenden Sie eine vertrauenswürdige, festgelegte Version und eine
nur an Loopback gebundene Benutzeroberfläche, beachten Sie die Authentifizierungshinweise und machen Sie
den Proxy-Port nicht öffentlich zugänglich.

## Mehrere Server gezielt konfigurieren

Weisen Sie jedem Server einen eigenen Namen, eine virtuelle Umgebung, Anmeldedaten und eine Store-
Zulassungsliste zu. Verwenden Sie keinen veränderlichen „aktuellen Store“ gemeinsam für mehrere Konfigurationen.
Halten Sie Entwicklungs- und Produktions-Hosts klar voneinander getrennt. Prüfen Sie doppelte Tool-
Namen und die Tool-Auswahl des Hosts, bevor Sie eine Anfrage senden.

Für diese App ist keine benutzerdefinierte VS-Code-Erweiterung erforderlich. Wenn Sie als
fortgeschrittene Übung eine solche erstellen, verwenden Sie die aktuellen Erweiterungs-APIs von VS Code und testen Sie sie mit dem
tatsächlich installierten Host, statt ein spekulatives Erweiterungsframework zu kopieren.

## Übung

Halten Sie die Host-Version, eine erfolgreiche Erkennung, einen Bericht, einen verweigerten Aufruf für einen nicht zugelassenen Store
und das MRTR-Verhalten bei Annehmen und/Abbrechen fest. Vergleichen Sie das Host-Ergebnis mit dem offiziellen
Client. Wenn der Host nicht aktuell ist, verwenden Sie statt eines Downgrades
der Lektion den SDK-Client.

Prüfen Sie Ihr Verständnis: Eine Konfiguration, die nur Seattle erlaubt, muss Redmond ablehnen,
auch wenn der Nutzer danach fragt. Wenn der Host das Zielprotokoll nicht verwenden kann,
bietet der SDK-Client eine separate Möglichkeit, die Anwendung zu überprüfen.

## Das haben Sie gelernt

Die Host-Konfiguration startet einen Prozess; Tool-Argumente und die serverseitige
Autorisierung regeln weiterhin jeden Vorgang.
[Zurück: Tests](../08-Testing/README.md) |
[Weiter: Bereitstellung](../10-Deployment/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->