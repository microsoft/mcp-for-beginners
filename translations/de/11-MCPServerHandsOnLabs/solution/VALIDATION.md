# Validierungsnachweise

Diese Lektion zielt auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validierungsdatum: **2026-12-03 UTC**. Umgebung: Windows x64, isolierte
**CPython 3.13.17** virtuelle Umgebung, offizielles **mcp 2.3.0**.

## Checks reproduzieren

Führe Folgendes aus `11-MCPServerHandsOnLabs/solution`:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Die virtuelle Umgebung wurde mit dem ausgewählten CPython-3.13.17-Interpreter erstellt.
Die Abhängigkeiten wurden erfolgreich mit gewöhnlichem pip und
Zertifikatsüberprüfung installiert, nachdem der TLS-Handshake beim Paketdownload durch uv fehlgeschlagen war.
Es wurden keine globalen Pakete und keine TLS-Umgehungsflags verwendet.

## Beobachtete Nachweise

| Prüfung | Ergebnis und Abgrenzung |
| --- | --- |
| Wiederherstellung der Abhängigkeiten | BESTANDEN in einer neuen isolierten Umgebung mit den festgelegten Anforderungen |
| Standardmäßige pytest-Suite | BESTANDEN: **39 bestanden, 1 übersprungen**, bei als Fehler behandelten Warnungen (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); es gibt keine SDK-Veraltungswarnungen mehr |
| Abhängigkeit-Konsistenz | BESTANDEN: `python -m pip check` meldet keine fehlerhaften Anforderungen |
| Python-Kompilierung | BESTANDEN: Laufzeitquellcode und Tests lassen sich kompilieren |
| Markdown-Lint | BESTANDEN: markdownlint-cli2 0.24.2, 17 Markdown-Dateien, keine Probleme; lange Tabellen-/Codezeilen sind durch die bereichsbezogene Konfiguration des Moduls ausgenommen |
| PowerShell-Beispiele | BESTANDEN: Alle PowerShell-Codeblöcke wurden mit dem nativen PowerShell-Parser geparst; externe Befehle wurden nicht allein deshalb ausgeführt, weil sie sich parsen ließen |
| Offizielles SDK-Tool-Routing | BESTANDEN für alle fünf Tools, beide Suchmodi, Validierung, verweigerte Speicher, Abbruch und Fälle mit Abhängigkeitsfehlern; explizite Wire-Ermittlung validiert/übernimmt die Serverantwort und bestätigt die ausgewählte Version |
| Stdio-JSON-RPC | BESTANDEN: Ermittlung, erforderliche Ergebnistypen, Fehler bei nicht unterstützter Version `-32022`, Fehler bei fehlender Ressource `-32602`, MRTR, Operator-Protokollierung auf stderr und keine Protokollbenachrichtigung für Logs, selbst wenn `logLevel` angegeben ist |
| Datenbankgrenze | BESTANDEN mit injiziertem Pool: transaktionslokaler Mandantenkontext, gebundene SQL-Werte, Rollback/Freigabe bei Fehlern und Abbruch |
| Provider-Grenze | BESTANDEN mit echtem HTTP-Client und injiziertem Transport: Bereitstellung, Bereich, Anforderungstext, Vektorvalidierung und redigierte Fehlermeldungen |
| Dokumentbeispiele | Python-Quelltextauszüge und SQL-/Konfigurationssyntax/Formprüfungen laufen in der standardmäßigen pytest-Suite; dies ist keine Ausführung bei einem externen Dienst |
| Inspector 2.17.0 | BESTANDEN: modernes `tools/list` und `tools/call` für alle fünf Tools über die echte Stdio-App/Router mit ausschließlich für Tests vorgesehenen externen Abhängigkeiten |

Inspector wurde aus dem offiziellen Quellcode der Version 2.17.0 erstellt unter
`2069a1a4d8c777360621f4c90c04017012bd5fae`, mit Node.js **26.14.0**.
Dies ist ein **Nachweis der Interoperabilität mit einem aus dem Quellcode erstellten Build**, und keine Behauptung, dass das
veröffentlichte npm-Artefakt installiert wurde. Der CLI-Aufruf verwendete den Python-
Interpreter der App und
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, sowie
`--connect-timeout 15000`. Anschließend wurde jedes Tool aufgerufen mit `--method tools/call`,
seinem `--tool-name`und explizitem `--tool-args-json`.

Das SDK kennzeichnet seine Hilfsfunktion für Log-Benachrichtigungen als veraltet (SEP-2577). Die
Anwendung ruft sie nicht mehr auf: Das Report-Tool protokolliert eine bereinigte Zeilenanzahl
über Pythons `logging` Modul nach stderr. Vor dieser Änderung
gab die Suite vier `MCPDeprecationWarning` Meldungen aus dem Aufruf der Hilfsfunktion aus; mit
als Fehler behandelten Warnungen besteht sie jetzt ohne Beanstandungen. Der Stdio-Wire-Test bestätigt
dass keine `notifications/message` gesendet wird, selbst wenn eine Anfrage
`io.modelcontextprotocol/logLevel`enthält, dass die stderr-Zeile erscheint und dass keine
dauerhafte Änderung der Protokollierungsebene vorgenommen wird.

### Erneute Validierung der Protokollierungsänderung am 2026-12-04

Die Suite wurde am 2026-12-04 UTC mit CPython 3.13.17 und den festgelegten
`mcp 2.3.0`. `httpx2` wurde zu **2.16.2** statt der festgelegten Version
**2.17.0**: Der erreichbare Paketindex endete bei 2.16.2 und der PyPI-Datei-
Host konnte den TLS-Handshake von diesem Rechner aus nicht abschließen. `mcp 2.3.0` benötigt nur
`httpx2>=2.10.0`exakte **Festlegung auf 2.17.0 ist hier NICHT VERIFIZIERT** Es wurden keine
TLS-Umgehungsflags oder globalen Installationen verwendet. Inspector wurde **nicht** für
diese Protokollierungsänderung erneut ausgeführt; die oben aufgeführten Inspector-Nachweise stammen von davor.

## Regression bei der Ermittlung im Fixed-Modus

SDK 2.3.0 lädt synthetische Ermittlung vorab für `Client(mode="2026-07-28")`;
`session.discover()` kann sie ohne Senden einer Anfrage zurückgeben. Das Beispiel und die
Protokolltests rufen jetzt `send_discover("2026-07-28")`auf, validieren die Rohantwort
als `DiscoverResult`übernehmen sie und prüfen `session.protocol_version`.

Die neue Regression beim Einstiegspunkt des Beispiels schlug mit dem ursprünglichen Client fehl:
Dabei wurde keine Ermittlungsanfrage beobachtet. Mit dem korrigierten Client besteht sie durch
echtes SDK-Routing. Gezielte Protokoll-, Stdio- und Dokumentprüfungen ergaben
**24 bestanden** (damals mit vier Warnungen zur SDK-Protokollierungshilfsfunktion, die inzwischen entfernt wurden):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Die vollständige Suite wurde mit dem oben angegebenen Ergebnis erneut ausgeführt. Frühere Inspector-Nachweise
bleiben unabhängig; Inspector wurde für diese Korrektur des Python-Clients nicht erneut ausgeführt.

## Ausdrücklich nicht verifiziert

- **Live-PostgreSQL/pgvector/RLS:** keine konfigurierte, mit Testdaten befüllte Testdatenbank.
  `test_live_database.py` wird ausdrücklich übersprungen, ohne `TEST_DATABASE_URL`.
  Mocks und der SQL-Parser gelten nicht als Nachweis für RLS.
- **Foundry:** kein Live-Endpunkt, keine Bereitstellung und keine Azure-Anmeldedaten; reale Datenaufnahme,
  Provider-Autorisierung, Ähnlichkeitsqualität, Latenz und Kontingentverhalten sind nicht verifiziert.
- **VS Code:** keine Interaktion mit der Desktopanwendung und kein Interoperabilitätstest mit einem konkreten Host-Build.
- **Container:** kein Docker-Build/und kein Basis-Image-/Plattformtest.
- **Cloud:** keine Azure-Bereitstellung und kein Test des HTTP-Autorisierungsserver-/Gateways,
  PostgreSQL-HA-/Failover, Empfang in Application Insights oder Messung der Cloudkosten.
- **Last/Sicherung:** kein Benchmark im Produktionsmaßstab und kein Live-Test zur Wiederherstellung einer Sicherung./-

Dies sind externe Abnahmeprüfungen mit klaren Voraussetzungen und keine Gründe,
die lauffähige MCP-App mit einem älteren Protokoll zu betreiben. Die
[Lektions-/Quellzuordnung](../README.md) unterscheidet Implementierung von angeleiteter
Arbeit der Betreiber.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->