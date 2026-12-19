# Übung mit alten Gegenstellen in TypeScript

> Diese Lektion behandelt die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist die TypeScript-Version der Übung der Lektion mit alten/modernen Gegenstellen.
Sie verbinden den offiziellen TypeScript-Client mit denselben eingefrorenen Gegenstellen, die auch die
[Python-Lösung](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) verwendet, und weisen anschließend anhand des Netzwerkverkehrs nach, welche Protokollrevision
verwendet wurde. Die Tests zeigen, wann SDK 2.4.0 auf 2025-11-25 zurückgreift, wann
es die Verbindung verweigert und wie sich ein stilles Downgrade verhindern lässt.

Lesen Sie zuerst die [Lektion](../../README.md) und die
[TypeScript-Migrationskarte](../../cards/typescript.md) . Sie erläutern die
Regeln, die diese Testsuite prüft.

## Voraussetzungen

- Node.js 26.14.0.
- Python 3.10 oder neuer auf Ihrem `PATH` als `python`. Die Gegenstellen verwenden nur die
  Python-Standardbibliothek, sodass Sie für sie nichts installieren müssen. Falls Ihr
  Interpreter `python3`heißt, setzen Sie `PYTHON=python3` , bevor Sie die
  Tests ausführen.

Der Client ist `@modelcontextprotocol/client` auf Version 2.4.0 festgelegt. TypeScript ist
auf 6.0.3 und `@types/node` auf 26.0.0 festgelegt. Der `cross-spawn` Override legt
den Upstream-Release-Commit 7.1.1 fest `f408280b07671b1c24d22c7282259016da80403a`,
– dieselbe Repository-Konvention, die auch die [zustandslose Kernlösung](../../../17-stateless-core/solution/typescript/README.md)
verwendet. npm prüft die Archivintegrität anhand der Lockdatei.

## Tests ausführen

Führen Sie in diesem Ordner Folgendes aus:

```powershell
npm ci
npm run build
npm test
```

Erwarten Sie `tests 30`, `pass 30` und `fail 0` in weniger als 15 Sekunden. Jeder Test
startet einen eigenen Gegenstellenprozess und beendet ihn am Ende des Tests.

## Funktionsweise der Testsuite

Die Tests enthalten keinen MCP-Server. Sie starten die Python-Gegenstellen aus
`../python` mit `python <peer>.py`:

| Gegenstelle | Beschreibung |
| --- | --- |
| `auth_error_peer.py` | Ein strikter stdio-Server für 2026-07-28. `get_forecast` benötigt `WEATHER_TOKEN=let-me-in`, andernfalls gibt er `-32010`zurück. Er beantwortet `initialize` mit `-32022`. |
| `legacy_peer.py` | Ein eingefrorener stdio-Server für 2025-11-25. `--discover-error` bestimmt, wie er antwortet auf `server/discover`. |
| `broken_peer.py` | Eine ausgefallene Gegenstelle, die nicht antwortet oder ungültige Daten ausgibt. |
| `http_peer.py` | Ein eingefrorener Streamable-HTTP-Server für 2025-11-25, der `server/discover` mit 400, 401 oder 403 beantwortet. |

Die Hilfsfunktionen in `src` erledigen die Arbeit des Labs:

- `trace.ts` zeichnet jede JSON-RPC-Nachricht auf, über stdio (`recordTransport`) oder
  HTTP (`recordingFetch`). `proveRevision()` entscheidet allein anhand des Traces,
  welche Revision verwendet wurde. `requireModern()` löst `SilentDowngradeError` aus, sofern
  der Trace nicht ein erfolgreiches `server/discover` und in jeder späteren Anfrage
  den Wert `2026-07-28` in `_meta`nachweist. Verwenden Sie dies als CI-Schutzprüfung.
- `peers.ts` startet die Gegenstellen. `InPlaceStdioClientTransport` ist eine leere
  Unterklasse von `StdioClientTransport`. SDK 2.4.0 führt die stdio-Sondierung nur für die Basisklasse auf einem
  kurzlebigen Schwesterprozess aus. Die Unterklasse hält
  die Sondierung daher auf dem Prozess der Sitzung, wo sie im Trace sichtbar ist.
- `outcomes.ts` meldet `unsupported` , wenn die Gegenstelle eine
  Funktion nicht bekannt gibt oder ein Tool nicht auflistet, ohne die Anfrage zu senden. Es meldet
  `failed` , wenn eine Anfrage gesendet wurde und fehlgeschlagen ist.
- `policy.ts` enthält die Berechtigungsregel des Labs, die in
  [Beobachtetes SDK-Verhalten](#observed-sdk-behavior).

## Was die einzelnen Tests nachweisen

Testnamen werden dargestellt als `suite > test`.

| Test | Nachweis | Regel |
| --- | --- | --- |
| eine Gegenstelle mit 2026-07-28 im Auto-Modus > erkennt 2026-07-28, sendet nie initialize und erhält schemakonforme strukturierte Inhalte | `mode: 'auto'` liefert `getProtocolEra() === 'modern'` und `2026-07-28`. Der Trace ist `server/discover`, `tools/list`, `tools/call`, jede Anfrage trägt `2026-07-28` in `_meta`, und `requireModern()` ist erfolgreich. | stdio: Ein Client für beide Protokollgenerationen "**SOLLTE** mit `server/discover` sondieren, bevor er eine andere Anfrage sendet“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| eine Gegenstelle mit 2026-07-28 im Auto-Modus > sondiert mit dem Basis-StdioClientTransport auf einem Schwesterprozess, sodass der Sitzungstrace die Protokollgeneration nicht nachweisen kann | Mit dem Basis- `StdioClientTransport`beginnt der Sitzungstrace bei `tools/list`, sodass `proveRevision()` meldet `unproven` und `requireModern()` eine Ausnahme auslöst, obwohl `getProtocolEra()` meldet `modern`. | Praxis: Die Protokollgeneration anhand eines aufgezeichneten Datenverkehrs nachweisen |
| eine Gegenstelle mit 2025-11-25 im Auto-Modus > greift auf initialize zurück, wenn server/discover method-not-found, invalid-params, einen implementierungsdefinierten Fehler oder ein leeres Ergebnis zurückgibt (4 Tests) | `-32601`, `-32602`, `-32000` und ein leeres Ergebnis führen alle zum Rückgriff auf `initialize` bei `2025-11-25`. Der Aufruf funktioniert weiterhin und `requireModern()` löst eine Ausnahme aus. | stdio: „Der Rückgriff **DARF NICHT** an einen bestimmten Fehlercode gebunden sein“ |
| eine Gegenstelle mit 2025-11-25 im Auto-Modus > zeigt initialize, aber nicht die Sondierung, wenn der Basis-StdioClientTransport auf einem Schwesterprozess sondiert | Bei der Sondierung auf einem Schwesterprozess zeigt der Sitzungstrace `initialize` und `notifications/initialized` und kein `server/discover`. | Praxis, wie oben |
| ein stilles Downgrade schlägt fehl > der Pin-Modus verweigert eine Gegenstelle mit 2025-11-25 vor initialize | `{ pin: '2026-07-28' }` weist mit `SdkError` dem Code `EraNegotiationFailed`zurück. Nur `server/discover` wurde gesendet. | [Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), moderner Client gegenüber Legacy-Server: „Bei stdio **SOLLTEN** Clients zuerst `server/discover` senden, um deterministisch fehlzuschlagen“ |
| ein stilles Downgrade schlägt fehl > der Pin-Modus mit Sondierung auf einem Schwesterprozess startet den eigenen Prozess der Sitzung nie | Bei der Sondierung auf einem Schwesterprozess schlägt der Pin-Modus fehl, bevor der Sitzungsprozess etwas sendet. | Versionierung, wie oben |
| ein stilles Downgrade schlägt fehl > der Standardmodus verwendet 2025-11-25 ohne Sondierung, und die Trace-Schutzprüfung erkennt dies | Der Standardmodus (`'legacy'`) sendet zuerst `initialize` , stellt eine Verbindung mit `2025-11-25`her, und der Aufruf funktioniert. Nur `requireModern()` bemerkt dies. | Praxis: die Trace-Schutzprüfung des Labs |
| ein stilles Downgrade schlägt fehl > der Standardmodus schlägt gegenüber einer Gegenstelle, die nur 2026-07-28 unterstützt, ausdrücklich fehl | Die strikte Gegenstelle weist `initialize` mit `UnsupportedProtocolVersionError` (`-32022`) und `supported: ['2026-07-28']`zurück, sodass `connect()` ablehnt. | [Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): Ein Legacy-Client gegenüber einem modernen Server schlägt fehl, und der Fehlercode ist implementierungsdefiniert. Ein ausschließlich moderner Server "**SOLLTE** die unterstützten Protokollversionen in jedem Fehler nennen, den er auf eine `initialize` -Anfrage zurückgibt“ |
| eine Gegenstelle, die nie auf die Sondierung antwortet > gilt bei stdio im Auto-Modus nach dem Sondierungs-Timeout von 500 ms als Legacy | Keine Antwort innerhalb von `probe.timeoutMs` führt zum Rückgriff auf `initialize`. | stdio: „antwortet nicht innerhalb eines angemessenen Zeitlimits: Der Server ist Legacy“ |
| eine Gegenstelle, die nie auf die Sondierung antwortet > schlägt im Pin-Modus fehl, statt zurückzugreifen | Dasselbe Ausbleiben einer Antwort führt im Pin-Modus zur Ablehnung mit `EraNegotiationFailed` . | Versionierung, wie oben: deterministisch fehlschlagen |
| eine Gegenstelle, die nie auf die Sondierung antwortet > schlägt innerhalb der Zeitgrenze fehl, wenn die Gegenstelle ausgefallen ist (keine Antwort, ungültige Daten) | Eine ausgefallene Gegenstelle führt innerhalb der Timeouts für Sondierung und Anfrage zur Ablehnung mit `SdkError` dem Code `RequestTimeout` . Der Trace bleibt `unproven`. | Praxis: Jede Wartezeit begrenzen |
| Authentifizierung wählt bei Streamable HTTP nie eine Protokollgeneration > ein 401 bei der Sondierung führt zur Ablehnung von connect() und sendet nie initialize | Ein 401 führt zur Ablehnung mit `SdkHttpError` dem Code `ClientHttpAuthentication`, Status 401. Der einzige HTTP-Austausch ist die Sondierung. | Praxis: 401 und 403 stammen aus der [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nicht aus der Versionierung |
| Authentifizierung wählt bei Streamable HTTP nie eine Protokollgeneration > ein 403 mit insufficient_scope wird als InsufficientScopeError weitergegeben und sendet nie initialize | Ein 403 mit `WWW-Authenticate: Bearer error="insufficient_scope"` führt zur Ablehnung mit `InsufficientScopeError`, was kein `SdkError`ist. Kein `initialize`. | Wie oben |
| Authentifizierung wählt bei Streamable HTTP nie eine Protokollgeneration > ein 403 ohne Zusatz bei der Sondierung führt zur Ablehnung mit ClientHttpForbidden | Ein 403 ohne diesen Header führt zur Ablehnung mit `SdkHttpError` dem Code `ClientHttpForbidden`. Der Test beantwortet die Sondierung mit einem lokalen `fetch` -Stub. | Wie oben |
| ein Ausfall ist bei Streamable HTTP kein Nachweis einer Protokollgeneration > ein 500 bei der Sondierung führt zur Ablehnung mit EraNegotiationFailed | Ein 500 führt zur Ablehnung mit `SdkHttpError` dem Code `EraNegotiationFailed`, Status 500. Verwendet einen Stub. | Praxis: Ein Ausfall ist kein Nachweis einer Protokollgeneration |
| ein Ausfall ist bei Streamable HTTP kein Nachweis einer Protokollgeneration > keine Antwort innerhalb des Sondierungs-Timeouts führt zur Ablehnung mit RequestTimeout | Eine hängende Sondierung führt über HTTP zur Ablehnung mit `SdkError` dem Code `RequestTimeout` . Es erfolgt kein Rückgriff. Verwendet einen Stub. | Wie oben |
| ein leerer 400 bei der Sondierung > greift im Auto-Modus auf 2025-11-25 zurück | Ein leerer 400 führt zum Rückgriff auf `initialize`, danach funktionieren `tools/list` und `tools/call` . | Streamable HTTP: Bei 400 "**SOLLTE** der Client den Antworttext untersuchen“; ein leerer Text bedeutet „Rückgriff auf `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| ein leerer 400 bei der Sondierung > schlägt im Pin-Modus fehl, statt zurückzugreifen | Derselbe 400 führt im Pin-Modus zur Ablehnung mit `EraNegotiationFailed` . | Wie oben |
| nicht unterstützt ist nicht fehlgeschlagen > meldet eine fehlende Funktion und ein fehlendes Tool als nicht unterstützt, ohne entsprechende Anfragen zu senden | `resources` und `get_alerts` sind `unsupported`. Weder `resources/list` noch `tools/call` wird gesendet. | Praxis: Nicht unterstützte und fehlgeschlagene Vorgänge erfordern unterschiedliche Lösungen |
| ein Berechtigungsfehler ist ein Fehlschlag, nie ein Downgrade > ein verweigerter tools/Aufruf ist fehlgeschlagen, und die Sitzung bleibt bei 2026-07-28 | `-32010` bei `tools/call` ist `failed`, die Protokollgeneration bleibt `modern`, und kein `initialize` wird gesendet. Mit dem Token ist der Aufruf `ok`. | Praxis: Zugangsdaten korrigieren, nie ein Downgrade durchführen |
| ein Berechtigungsfehler ist ein Fehlschlag, nie ein Downgrade > der Auto-Modus von SDK 2.4.0 deutet eine verweigerte stdio-Sondierung als Legacy und sendet initialize | Mit `--guard-discover`erhält die Sondierung `-32010`, und `'auto'` sendet dennoch `initialize` . Dokumentiert das SDK-Verhalten. | stdio, dem Wortlaut nach: „jeder andere Fehler ... der Server ist Legacy“ |
| ein Berechtigungsfehler ist ein Fehlschlag, nie ein Downgrade > die Schutzprüfung des Labs stoppt eine verweigerte stdio-Sondierung vor initialize | `refusePermissionFallback()` weist `connect()` mit `PermissionDeniedError` zurück, bevor `initialize` gesendet wird. | Praxis: die bewusste Abweichung des Labs vom Wortlaut |
| ein Berechtigungsfehler ist ein Fehlschlag, nie ein Downgrade > auch der Pin-Modus stoppt eine verweigerte stdio-Sondierung vor initialize | Der Pin-Modus lehnt mit `EraNegotiationFailed`ab, und nur `server/discover` wurde gesendet. | Versionierung, wie oben: deterministisch fehlschlagen |
| strukturierte Inhalte, die gegen das Ausgabeschema verstoßen > wird vom Client abgelehnt und als fehlgeschlagen gemeldet (modern, legacy) | Mit `--bad-output`, `callTool()` wirft `ProtocolError` `-32602` „Structured content does not match the tool's output schema“, in beiden Epochen. Der fehlerhafte Inhalt wird übertragen, also wurde das Tool ausgeführt. | [Werkzeuge](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Server **MÜSSEN** strukturierte Ergebnisse bereitstellen, die diesem Schema entsprechen“ und „Clients **SOLLTEN** strukturierte Ergebnisse anhand dieses Schemas validieren“ |
| strukturierte Inhalte, die gegen das Ausgabeschema verstoßen > wird von SDK 2.4.0 nicht geprüft, wenn callTool() vor listTools ausgeführt wird() | Ohne einen vorherigen `listTools()`, `callTool()` gibt es den fehlerhaften Inhalt ohne Fehler zurück. Dokumentiert das SDK-Verhalten. | Wie oben |

## Beobachtetes SDK-Verhalten

Diese Ergebnisse stammen aus den Testläufen vom 2026-12-05 mit SDK 2.4.0, Node.js 26.14.0
und Python 3.13.14 unter Windows.

- **Die stdio-Probe wird in einem separaten Prozess ausgeführt.** Die Basis
  `StdioClientTransport` führt die Proben in einem kurzlebigen zweiten Prozess aus, sodass Ihr
  Sitzungs-Trace niemals `server/discover`anzeigt. Verwenden Sie eine Unterklasse wie
  `InPlaceStdioClientTransport`, wenn Sie die Probe im selben Trace benötigen.
- **Die Authentifizierung über HTTP wählt niemals eine Epoche aus.** Ein 401 liefert
  `SdkHttpError(ClientHttpAuthentication)` und ein schlichtes 403 liefert
  `SdkHttpError(ClientHttpForbidden)`. Ein 403 mit
  `error="insufficient_scope"` liefert `InsufficientScopeError` stattdessen: Der
  Scope-Eskalationspfad des Transports löst ihn aus, wenn Sie keinen
  OAuth-Anbieter konfiguriert haben, und der Fehler erreicht `connect()` unverändert. Fangen Sie beide ab, wenn
  Sie 403 behandeln. Python SDK 2.3.0 greift bei einem schlichten 401 auf die ältere Variante zurück; TypeScript SDK
  2.4.0 tut das nicht.
- **Ein Berechtigungsfehler bei der stdio-Probe wählt eine Epoche aus.** `'auto'`
  behandelt `-32010` wie jeden anderen nicht erkannten Fehler und sendet `initialize`.
  Das entspricht dem Wortlaut der stdio-Regel, verbirgt aber das eigentliche Problem.
  Verwenden Sie den Pin-Modus oder eine Schutzbedingung wie `refusePermissionFallback()`.
- **Die Ausgabevalidierung benötigt einen gefüllten Cache.** `callTool()` prüft
  `structuredContent` gegen die `outputSchema` die durch einen früheren
  `listTools()`im Cache gespeichert wurde, und zwar in beiden Epochen. Ohne diesen Aufruf wird die Ausgabe nicht validiert. Deshalb
  listet `tryTool()` zuerst die Tools auf.
- **Ein nicht reagierender stdio-Peer erreicht `initialize`.** Stille bei der stdio-Probe
  bedeutet legacy, also sendet `'auto'` und läuft dann mit `initialize` in eine Zeitüberschreitung. Übergeben Sie
  `RequestTimeout`, um `{ timeout }` zu `connect()` damit diese Wartezeit zu begrenzen.

## Nicht abgedeckt

**NICHT VERIFIZIERT:**

- **Linux und macOS.** Die Testsuite wurde nur unter Windows ausgeführt. Die Beispiel-CI führt sie unter
  Linux aus, aber bisher hat kein CI-Lauf sie tatsächlich ausgeführt.
- **Der `-32022` korrigierende Retry.** prüft, dass ein Client
  einmal mit einer gemeinsamen Version erneut versucht, nachdem `-32022`. Dieser Port tut das nicht, denn
  dafür müsste der Client zunächst eine unbekannte Version anbieten. Die
  `supportedProtocolVersions` Option des SDK könnte dies ermöglichen, wurde aber nicht getestet.
- **`-32020` und `-32021` bei der Probe.** Kein eingefrorener Peer sendet sie, daher wurde die
  Behandlung durch das SDK nicht getestet.
- **Öffentliches `npm ci`.** Die Lockdatei enthält den internen npm-Proxy, den auch die
  anderen eingecheckten Lockdateien verwenden. `npm ci` aus der öffentlichen Registry wurde nicht
  ausgeführt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->