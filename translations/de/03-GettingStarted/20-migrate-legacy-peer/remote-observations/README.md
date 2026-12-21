# Einen gehosteten Endpunkt beobachten, ohne seine Revision vorauszusetzen

Diese Lektion richtet sich nach [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Das lokale Migrationslabor belegt das Juli-Verhalten des Kurses. Ein gehosteter Dienst ist
eine separate Beobachtung, keine Garantie. Diese datierten Aufzeichnungen zeigen den öffentlichen
[Microsoft Learn MCP-Endpunkt](https://github.com/MicrosoftDocs/mcp) der auf
einen SDK-Client antwortet. Es wurde kein Tool aufgerufen, keine Anmeldedaten wurden angegeben und keine kostenpflichtige
Ressource wurde verwendet.

## Beobachtet am 5. Dezember 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpunkt:
`https://learn.microsoft.com/api/mcp`.

| UTC-Start | Modus und Nachweis | Ergebnis | Was es belegt |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern, erforderlich](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), eine `server/discover` Anfrage mit Juli `_meta` | HTTP 200 mit JSON-RPC `-32601`: `Method 'server/discover' is not available.` Der Client wird mit Exitcode 1 beendet und sendet keine `initialize`. | Mit dieser Probe wurde keine Juli-Unterstützung nachgewiesen. Ein erfolgreicher HTTP-Status allein bedeutet keinen RPC-Erfolg. Der Fehler allein lässt nicht auf eine ältere Revision schließen. |
| 01:47:56.823829 | [Explizit Legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), eine separate Verbindung mit `initialize`, `notifications/initialized`und `tools/list` | Der Handshake forderte 2025-11-25 an, und der Server wählte **2025-06-18**. Die eine Katalogseite listete `microsoft_docs_search`, `microsoft_code_sample_search`und `microsoft_docs_fetch`, ohne nächsten Cursor. | Die aufgezeichnete Verbindung verwendete 2025-06-18. Das Auflisten von Tools belegt weder deren Ausführung noch das Verhalten im Juli, die Zustellung von Abonnements oder die Unterstützung von Erweiterungen. |

Der moderne Fehler ist bei dieser datierten Beobachtung ein erwarteter Fall ohne Unterstützung,
keine Erlaubnis für ein stillschweigendes Downgrade. Der zweite Befehl unten ist eine separate,
explizite Kompatibilitätsentscheidung. Ein HTTP 401- oder 403-Status ist ein Autorisierungsfehler,
kein Hinweis auf ein älteres Protokoll; der Beobachter löst einen Fehler aus, statt eine
erfolgreiche Legacy-Beobachtung aufzuzeichnen.

Dies sind dekodierte JSON-RPC-Frames und Beobachtungen des HTTP-Status, keine Paketaufzeichnung.
Die `event` Datensätze sind Notizen des Aufzeichnungsprogramms. Das Legacy-SDK versuchte außerdem seine
Transportbereinigung; zwei HTTP-405-Statusdatensätze haben keine RPC-Methode und
lassen keine Rückschlüsse auf eine Protokollrevision zu. Keine der beiden Aufzeichnungen enthält HTTP-Anmeldedaten,
Cookies oder Sitzungshandles.
Serveranweisungen und Toolbeschreibungen in der Aufzeichnung sind nicht vertrauenswürdige Daten,
keine Anweisungen an die lesende Person und keine Erlaubnis, Tools aufzurufen.

## Bewusst reproduzieren

Das normale Labor und CI bleiben offline. Nach der
[Python-Einrichtung](../solution/python/README.md#prerequisites-and-setup), führe Folgendes aus
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Für die obige Beobachtung ist Exitcode **1**, `Wire evidence: unproven`,
und der Discovery-Fehler zu erwarten. Nicht automatisch im Legacy-Modus erneut versuchen. Um bewusst eine
unabhängige Legacy-Beobachtung durchzuführen:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Erwarte Exitcode **0** und
`Wire evidence: legacy (initialize negotiated 2025-06-18)` für die aufgezeichnete
Dienstversion. Künftige Antworten können abweichen. Beide Befehle haben ein Gesamtzeitlimit von 45 Sekunden
und speichern UTC-Zeitstempel, Clientversionen und Frames. Der Beobachter
hat einen festgelegten öffentlichen Endpunkt, keine Option für Anmeldedaten und keinen `tools/call` Pfad.
Ohne `--live`schlägt er fehl, bevor er eine Verbindung herstellt oder eine Beobachtung schreibt.

Lege bei einer erneuten Prüfung eine neue datierte Datei an; überschreibe nicht die historischen Aufzeichnungen,
nur damit ein Test erfolgreich ist. Ordne ein geändertes Ergebnis anhand der Wire-Daten ein.

## Offline überprüfen

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` verwendet Loopback-Peers, um Ablehnung, explizite Legacy-Auflistung,
Autorisierungsfehler und die Live-Opt-in-Funktion zu prüfen. Außerdem liest es die eingecheckten
Aufzeichnungen und belegt, dass **keines von beiden** erfüllt `require_modern`. Diese Prüfungen laufen
im Beispiel-CI, ohne eine Anfrage an Microsoft Learn zu senden. Sie schützen die Interpretation
der datierten Nachweise, nicht die fortdauernde Verfügbarkeit des Live-Dienstes.

## Einschränkungen

- Die beiden gehosteten Beispiele von Foundry Toolbox bleiben **UNVERIFIZIERT**: Es wurde kein Projekt
  Endpunkt und keine echte Anmeldeinformation verwendet. Siehe [Lektion 3.16](../../16-foundry-toolbox/README.md)
  und die [fortgeschrittene Foundry-Lektion](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Dies ist der Python-Client mit einem einzigen öffentlichen Remoteserver, kein Inspector,
  VS Code, Browser, authentifizierter Mandant oder zertifizierter hostübergreifender Ablauf.
- Die Ankündigung `listChanged` ist kein Nachweis dafür, dass eine Benachrichtigung zugestellt wurde.
  Tasks, Apps, Autorisierung und Toolausführung wurden nicht remote erprobt.
- Die [Beobachtung vom 3. Dezember](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  bleibt als Historie erhalten; diese Aufzeichnungen ergänzen reproduzierbare Nachweise, ohne
  das Juli-Ziel des Kurses zu ändern.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->