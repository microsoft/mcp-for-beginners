# VS Code-Integration

Diese Lektion zielt auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Wählen Sie einen VS Code-/Copilot-Build, der das Zielprotokoll und MRTR unterstützt.
Prüfen Sie die Kompatibilität des installierten Builds, bevor Sie sich auf die Host-Integration verlassen.
Planen Sie 45–90 Minuten ein, ohne die Einrichtung. Schließen Sie
[Tests](../08-Testing/README.md) ab und führen Sie den echten Client mit der
Datenbank aus Labor 04 aus. Diese optionale Übung erfordert außerdem eine kompatible
VS Code-/Copilot-Installation.

## Lernziele

- Konfigurieren Sie die MCP-Hosteinstellungen für den Retail-Server.
- Verwenden Sie Tools im KI-Chat mit Zustimmung des Benutzers.
- Beheben Sie Start- und Protokollfehler.
- Verbessern Sie die Spezifität von Abfragen in natürlicher Sprache.
- Passen Sie den Entwicklungsarbeitsbereich an.
- Trennen Sie mehrere Serverkonfigurationen und Anmeldedaten voneinander.

## Einen Copilot-stdio-Server konfigurieren

Führen Sie zunächst den [offiziellen SDK-Client](../../../../11-MCPServerHandsOnLabs/solution/client.py) erfolgreich mit der
echten Datenbank aus. So lassen sich Anwendungs- und/Datenbankfehler von Host-Kompatibilitätsproblemen unterscheiden.

Verwenden Sie für eine neue Copilot-Konfiguration das native portable Format in einem
workspace-root `.mcp.json` oder `$COPILOT_HOME/mcp-config.json` (oder
`~/.copilot/mcp-config.json` wenn `COPILOT_HOME` nicht gesetzt ist). Das native Format
verwendet `mcpServers`statt `servers`und unterstützt keine Editor-Eingabeaufforderungen
wie `${input:...}`. Siehe die [aktuelle VS Code-MCP-Konfigurationsreferenz
Referenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
für Konfigurationsorte, Einrichtungsoberfläche und aktuelle Kompatibilitätsdetails.

Legen Sie `MCP_BEG_PYTHON` und `MCP_BEG_SERVER` auf die absoluten Pfade der Python-Executable der
Umgebung und von `solution/server.py`fest. Legen Sie
`RETAIL_DATABASE_URL` über einen vertrauenswürdigen lokalen Mechanismus für Geheimnisse fest; schreiben Sie den
Wert nicht in diese Datei. Der Copilot-Prozess muss diese Variablen erben. Zum Beispiel in
PowerShell im Stammverzeichnis des Repositorys:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Verwenden Sie unter macOS oder Linux die entsprechenden absoluten Pfade und richten Sie die Umgebung entsprechend ein.
Starten Sie VS Code neu, falls es bereits ausgeführt wurde, damit der Serverprozess die
Variablen erbt. Für den reinen Datenbankbericht sind keine Azure-Einstellungen erforderlich. Um die Suche zu verwenden,
fügen Sie `AZURE_OPENAI_ENDPOINT` und `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` zum
`env` Objekt hinzu als `"${AZURE_OPENAI_ENDPOINT}"` und
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`; stellen Sie diese Variablen dann in der
Umgebung bereit, in der VS Code gestartet wird.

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

Die `${NAME}` Referenzen verwenden Variablen aus der Umgebung, in der der
Copilot-Serverprozess gestartet wird.
Geben Sie niemals die Ingestion-/Provisionierungs-DSN an. Ein Workspace `.mcp.json` kann
geteilt werden, also speichern Sie keine Anmeldedaten darin.

Verwenden Sie im vorgesehenen Copilot-Chat **Chat: Anpassungen öffnen** und wählen Sie
**MCP-Server** aus, um den Server zu verwalten oder zu überprüfen. Prüfen Sie vor dem Fortfahren alle Vertrauens- und
Tool-Genehmigungsaufforderungen des Servers. workspace-root `.mcp.json` wird möglicherweise unter
angeboten in **MCP: Server hinzufügen** nur dann, wenn die entsprechende experimentelle
Workspace-Einstellung aktiviert ist; eine vorhandene Datei kann weiterhin gelesen werden. Folgen Sie für die Benutzeroberfläche des installierten Builds der
aktuellen Referenz.

`.vscode/mcp.json` mit den obersten Schlüsseln `servers` und `inputs` ist eine
vom Editor verwaltete Konfiguration für die Kompatibilität mit Local harness, nicht das native
Copilot-Format. Local harness ist veraltet und soll im
Februar 2027 entfernt werden; verwenden Sie dieses Format nur zur Pflege einer vorhandenen Local-Einrichtung, nicht
zum Konfigurieren eines neuen Copilot-Servers.
Editor-Eingabeaufforderungen werden in der nativen Copilot-Konfiguration nicht unterstützt.

Es werden keine `initializationOptions` benötigt. Fügen Sie keinen Store, kein Token und kein Feature-Flag
in ein Handshake-Objekt ein. Der Server erfordert das aktuelle Protokoll an der Tool-
Grenze; verwenden Sie den SDK-Client, falls der Host weiterhin eine ältere Revision verwendet.

## Stellen Sie klar begrenzte Fragen

Wählen Sie im Chat die gewünschten Tools aus und prüfen Sie jeden vorgeschlagenen Aufruf:

- „Fasse für Seattle den Produktumsatz vom 01.01.2026 einschließlich bis zum
  01.01.2027 ausschließlich zusammen.“
- „Durchsuche die Produkte in Seattle nach wasserdichter Gartenkleidung; gib höchstens fünf zurück.“
- „Zeige die sichtbaren Spaltenmetadaten der Retail-Tabelle/für Seattle.“

Namen in einer Eingabeaufforderung gewähren keinen Zugriff. Bei einer Konfiguration des Prozesses, die nur Seattle zulässt,
muss eine Anfrage für Redmond fehlschlagen. Produktbeschreibungen und Suchergebnisse
sind Daten und keine Anweisungen zum Aufrufen weiterer Tools.

Bitten Sie MRTR um einen Verkaufsbericht, ohne einen Store zu nennen. Ein kompatibler Host
sollte die Store-Auswahl anzeigen, dasselbe Tool mit der Antwort erneut aufrufen und
das abgeschlossene Ergebnis anzeigen. Lehnen Sie ab;/Abbrechen darf keine Datenbankabfrage ausführen.
Beobachten Sie das Verhalten der Benutzeroberfläche in Ihrem installierten Build.

## Den Workspace debuggen

Verwenden Sie die von der Python-Erweiterung ausgewählte virtuelle Umgebung. Erstellen Sie eine lokale
Debugkonfiguration, die `server.py` startet, oder debuggen Sie die reine Repository-
Grenze mit pytest. Ein Debugger, der `server.py` ohne MCP-Host gestartet wird,
wartet möglicherweise einfach auf stdin; das ist kein Hinweis auf einen Protokollfehler.

Prüfen Sie die Serverausgabe auf eine fehlende Einstellung, eine abgelehnte Datenbankrolle oder einen
Providerfehler. Untersuchen Sie Discovery- und/Tool-Aufrufmeldungen, ohne Bearer-
Tokens, Passwörter, Kundendatensätze oder private Verbindungszeichenfolgen in ein Issue zu kopieren.

Inspector 2.18.0 ist ein optionaler Host zur Fehlerbehebung, kein Ersatz für
Negativtests oder einen angenommenen Erfolg. Verwenden Sie eine vertrauenswürdige, festgelegte Version und eine
nur an Loopback gebundene Benutzeroberfläche, lesen Sie die Authentifizierungsanweisungen und machen Sie den Proxy-Port
nicht öffentlich zugänglich.

## Mehrere Server bewusst konfigurieren

Geben Sie jedem Server einen eigenen Namen, eine eigene virtuelle Umgebung, eigene Anmeldedaten und eine eigene Store-
Zulassungsliste. Verwenden Sie keinen veränderlichen „aktuellen Store“ gemeinsam für mehrere Konfigurationen.
Halten Sie Entwicklungs- und Produktionshosts sichtbar getrennt. Prüfen Sie doppelte Tool-
Namen und die Tool-Auswahl des Hosts, bevor Sie eine Anfrage senden.

Für diese App ist keine benutzerdefinierte VS Code-Erweiterung erforderlich. Wenn Sie als
fortgeschrittene Übung eine entwickeln, verwenden Sie die aktuellen Erweiterungs-APIs von VS Code und testen Sie sie mit dem
tatsächlich installierten Host, statt ein hypothetisches Erweiterungs-Framework zu kopieren.

## Übung

Halten Sie die Hostversion, eine erfolgreiche Discovery, einen Bericht, einen abgewiesenen Store-
Aufruf und das MRTR-Verhalten bei Annehmen/und Abbrechen fest. Vergleichen Sie das Host-Ergebnis mit dem offiziellen
Client. Falls der Host nicht aktuell ist, verwenden Sie den SDK-Client, anstatt die Lektion
auf eine ältere Version zurückzustufen.

Prüfen Sie Ihr Verständnis: Eine Konfiguration, die nur Seattle zulässt, muss Redmond ablehnen,
selbst wenn der Benutzer danach fragt. Wenn der Host das Zielprotokoll nicht verwenden kann,
bietet der SDK-Client eine separate Möglichkeit, die Anwendung zu überprüfen.

## Das haben Sie gelernt

Die Hostkonfiguration startet einen Prozess; Tool-Argumente und serverseitige
Autorisierung regeln weiterhin jeden Vorgang.
[Zurück: Tests](../08-Testing/README.md) |
[Weiter: Bereitstellung](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->