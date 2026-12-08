# Übung mit einem älteren Peer in TypeScript

> Diese Lektion richtet sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist die TypeScript-Version der Übung mit einem älteren Peer aus der Lektion/mit einem modernen Peer.
Du verbindest den offiziellen TypeScript-Client mit denselben eingefrorenen Peers wie in der
[Python-Lösung](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) und weist dann anhand der übertragenen Daten nach, welche Protokoll
revision verwendet wurde. Die Tests zeigen, wann SDK 2.4.0 auf 2025-11-25 zurückfällt, wann
es die Verbindung verweigert und wie sich ein stilles Downgrade verhindern lässt.

Lies zuerst die [Lektion](../../README.md) und die
[TypeScript-Migrationskarte](../../cards/typescript.md) . Sie erklären die
Regeln, die diese Testsuite prüft.

## Was du benötigst

- Node.js 26.14.0.
- Python 3.10 oder neuer auf deinem `PATH` unter `python`. Die Peers verwenden ausschließlich die
  Python-Standardbibliothek, du musst also nichts für sie installieren. Wenn dein
  Interpreter `python3`heißt, setze `PYTHON=python3` bevor du die
  Tests ausführst.

Der Client ist auf `@modelcontextprotocol/client` 2.4.0 festgelegt. TypeScript ist auf
6.0.3 und `@types/node` auf 26.0.0 festgelegt. Die `cross-spawn` Override-Einstellung legt
den Upstream-Release-Commit 7.1.1 fest, `f408280b07671b1c24d22c7282259016da80403a`,
dieselbe Repository-Konvention, die auch die [zustandslose Core-Lösung](../../../17-stateless-core/solution/typescript/README.md)
verwendet. npm prüft die Archivintegrität der Lockdatei.

## Tests ausführen

Führe in diesem Ordner Folgendes aus:

```powershell
npm ci
npm run build
npm test
```

Erwarte `tests 30`, `pass 30` und `fail 0` in weniger als 15 Sekunden. Jeder Test
startet einen eigenen Peer-Prozess und beendet ihn, sobald der Test abgeschlossen ist.

## So funktioniert die Testsuite

Die Tests enthalten keinen MCP-Server. Sie starten die Python-Peers aus
`../python` mit `python <peer>.py`:

| Peer | Beschreibung |
| --- | --- |
| `auth_error_peer.py` | Ein strikter stdio-Server für 2026-07-28. `get_forecast` benötigt `WEATHER_TOKEN=let-me-in`, andernfalls gibt er `-32010`zurück. Er antwortet `initialize` mit `-32022`. |
| `legacy_peer.py` | Ein eingefrorener stdio-Server für 2025-11-25. `--discover-error` legt fest, wie er antwortet `server/discover`. |
| `broken_peer.py` | Ein toter Peer, der schweigt oder unleserliche Daten schreibt. |
| `http_peer.py` | Ein eingefrorener Streamable-HTTP-Server für 2025-11-25, der mit 400, 401 oder 403 antwortet. `server/discover` mit 400, 401 oder 403. |

Die Helfer in `src` übernehmen die Laborarbeit:

- `trace.ts` zeichnet jede JSON-RPC-Nachricht auf, über stdio (`recordTransport`) oder
  HTTP (`recordingFetch`). `proveRevision()` ermittelt allein anhand des Mitschnitts,
  welche Revision verwendet wurde. `requireModern()` wirft einen Fehler, `SilentDowngradeError` wenn
  der Mitschnitt keinen erfolgreichen `server/discover` und jede spätere Anfrage
  mit `2026-07-28` in `_meta`enthält. Verwende es als CI-Schutz.
- `peers.ts` startet die Peers. `InPlaceStdioClientTransport` ist eine leere
  Unterklasse von `StdioClientTransport`. SDK 2.4.0 führt die stdio-Sondierung nur für die Basisklasse in einem
  kurzlebigen separaten Prozess aus. Die Unterklasse hält die
  Sondierung deshalb im Prozess der Sitzung, wo der Mitschnitt sie erfassen kann.
- `outcomes.ts` meldet `unsupported` wenn der Peer keine
  Fähigkeit ankündigt oder kein Tool auflistet, ohne die Anfrage zu senden. Es meldet
  `failed` wenn eine Anfrage gesendet wurde und fehlschlug.
- `policy.ts` enthält die Berechtigungsregel des Labors, beschrieben unter
  [Beobachtetes SDK-Verhalten](#observed-sdk-behavior).

## Was die einzelnen Tests nachweisen

Die Testnamen sind als `suite > test`.

| Test | Nachweis | Regel |
| --- | --- | --- |
| ein Peer für 2026-07-28 im Auto-Modus > ermittelt 2026-07-28, sendet niemals initialize und erhält schema-konforme strukturierte Inhalte | `mode: 'auto'` liefert `getProtocolEra() === 'modern'` und `2026-07-28`. Der Mitschnitt ist `server/discover`, `tools/list`, `tools/call`, jede Anfrage enthält `2026-07-28` in `_meta`und `requireModern()` ist erfolgreich. | stdio: ein Client für beide Protokollgenerationen "**SOLLTE** mit `server/discover` sonden, bevor er eine andere Anfrage sendet" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| ein Peer für 2026-07-28 im Auto-Modus > sondiert mit dem Basiswert StdioClientTransport in einem separaten Prozess, sodass der Sitzungsmitschnitt die Protokollgeneration nicht belegen kann | Mit dem Basiswert `StdioClientTransport`beginnt der Sitzungsmitschnitt bei `tools/list`, daher `proveRevision()` besagt `unproven` und `requireModern()` wirft einen Fehler, obwohl `getProtocolEra()` besagt `modern`. | Übung: Belege die Protokollgeneration anhand eines aufgezeichneten Datenverkehrs |
| ein Peer für 2025-11-25 im Auto-Modus > fällt auf initialize zurück, wenn der Server bei/discover mit method-not-found, invalid-params, einer implementierungsdefinierten Antwort oder einem leeren Ergebnis antwortet (4 Tests) | `-32601`, `-32602`, `-32000` und ein leeres Ergebnis führen alle zum Rückfall auf `initialize` bei `2025-11-25`. Der Aufruf funktioniert weiterhin, und `requireModern()` wirft einen Fehler. | stdio: „Der Rückfall **DARF NICHT** von einem bestimmten Fehlercode abhängen“ |
| ein Peer für 2025-11-25 im Auto-Modus > zeigt initialize, aber nicht die Sondierung, wenn das Basis-StdioClientTransport in einem separaten Prozess sondiert | Mit der Sondierung im separaten Prozess zeigt der Sitzungsmitschnitt `initialize` und `notifications/initialized` und kein `server/discover`. | Übung wie oben |
| ein stilles Downgrade schlägt fehl > der Pin-Modus verweigert einen Peer für 2025-11-25 vor initialize | `{ pin: '2026-07-28' }` weist mit `SdkError` Code `EraNegotiationFailed`ab. Nur `server/discover` wurde gesendet. | [Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): moderner Client mit älterem Server: „Bei stdio SOLLTEN Clients **SOLLTE** zuerst `server/discover` senden, um deterministisch fehlzuschlagen“ |
| ein stilles Downgrade schlägt fehl > der Pin-Modus mit einer Sondierung in einem separaten Prozess startet den sitzungseigenen Prozess nie | Mit der Sondierung im separaten Prozess schlägt der Pin-Modus fehl, bevor der Sitzungsprozess etwas sendet. | Übung wie oben |
| ein stilles Downgrade schlägt fehl > der Standardmodus verwendet 2025-11-25 ohne Sondierung, und die Mitschnittprüfung erkennt das | Der Standardmodus (`'legacy'`) sendet `initialize` zuerst, stellt die Verbindung mit `2025-11-25`her und der Aufruf funktioniert. Nur `requireModern()` bemerkt es. | Übung: die Mitschnittprüfung des Labors |
| ein stilles Downgrade schlägt fehl > der Standardmodus schlägt bei einem Peer fehl, der ausschließlich 2026-07-28 unterstützt | Der strikte Peer verweigert `initialize` mit `UnsupportedProtocolVersionError` (`-32022`) und `supported: ['2026-07-28']`, daher `connect()` wird die Anfrage abgelehnt. | [Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): Ein älterer Client mit einem modernen Server schlägt fehl, und der Fehlercode ist implementierungsdefiniert. Ein Server, der ausschließlich moderne Versionen unterstützt, "**SOLLTE** die unterstützten Protokollversionen in jedem Fehler nennen, den er an eine `initialize` Anfrage zurückgibt“ |
| ein Peer, der nie auf die Sondierung antwortet > gilt nach dem 500-ms-Timeout der Sondierung im Auto-Modus bei stdio als veraltet | Keine Antwort innerhalb von `probe.timeoutMs` führt zum Rückfall auf `initialize`. | stdio: „antwortet nicht innerhalb eines angemessenen Zeitlimits: Der Server ist veraltet“ |
| ein Peer, der nie auf die Sondierung antwortet > wird im Pin-Modus abgelehnt, statt auf eine ältere Version zurückzufallen | Dasselbe Schweigen führt im Pin-Modus zur Ablehnung mit `EraNegotiationFailed` . | Versionierung wie oben: deterministisch fehlschlagen |
| ein Peer, der nie auf die Sondierung antwortet > schlägt innerhalb des Zeitlimits fehl, wenn der Peer tot ist (schweigt oder unleserliche Daten sendet) | Ein toter Peer wird mit `SdkError` Code `RequestTimeout` innerhalb der Zeitlimits für Sondierung und Anfrage abgelehnt. Der Mitschnitt bleibt `unproven`. | Übung: Jede Wartezeit begrenzen |
| Die Authentifizierung wählt über Streamable HTTP nie eine Protokollgeneration aus > ein 401 bei der Sondierung lehnt die Verbindung ab() und sendet niemals initialize | Ein 401 führt zur Ablehnung mit `SdkHttpError` Code `ClientHttpAuthentication`, Status 401. Der einzige HTTP-Austausch ist die Sondierung. | Übung: 401 und 403 stammen von der [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nicht von der Versionierung |
| Die Authentifizierung wählt über Streamable HTTP nie eine Protokollgeneration aus > ein 403 mit insufficient_scope wird als InsufficientScopeError weitergegeben und sendet niemals initialize | Ein 403 mit `WWW-Authenticate: Bearer error="insufficient_scope"` wird mit `InsufficientScopeError`abgelehnt, was kein `SdkError`ist. Kein `initialize`. | Wie oben |
| Die Authentifizierung wählt über Streamable HTTP nie eine Protokollgeneration aus > ein einfacher 403 bei der Sondierung führt zur Ablehnung mit ClientHttpForbidden | Ein 403 ohne diesen Header führt zur Ablehnung mit `SdkHttpError` Code `ClientHttpForbidden`. Der Test beantwortet die Sondierung mit einem lokalen `fetch` Stub. | Wie oben |
| Ein Ausfall ist über Streamable HTTP kein Beleg für eine Protokollgeneration > ein 500 bei der Sondierung führt zur Ablehnung mit EraNegotiationFailed | Ein 500 führt zur Ablehnung mit `SdkHttpError` Code `EraNegotiationFailed`, Status 500. Verwendet einen Stub. | Übung: Ein Ausfall ist kein Beleg für eine Protokollgeneration |
| Ein Ausfall ist über Streamable HTTP kein Beleg für eine Protokollgeneration > keine Antwort innerhalb des Sondierungszeitlimits führt zur Ablehnung mit RequestTimeout | Eine hängende Sondierung führt zur Ablehnung mit `SdkError` Code `RequestTimeout` über HTTP. Es erfolgt kein Rückfall. Verwendet einen Stub. | Wie oben |
| ein leeres 400 bei der Sondierung > führt im Auto-Modus zum Rückfall auf 2025-11-25 | Ein leeres 400 führt zum Rückfall auf `initialize`, dann `tools/list` und `tools/call` funktionieren. | Streamable HTTP: Bei 400 "**SOLLTE** der Client den Antworttext untersuchen“; ein leerer Antworttext bedeutet „auf `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| ein leeres 400 bei der Sondierung > wird im Pin-Modus abgelehnt, statt auf eine ältere Version zurückzufallen | Dasselbe 400 führt zur Ablehnung mit `EraNegotiationFailed` im Pin-Modus. | Wie oben |
| Nicht unterstützt ist nicht fehlgeschlagen > meldet eine fehlende Fähigkeit und ein fehlendes Tool als nicht unterstützt, ohne sie zu senden | `resources` und `get_alerts` werden als `unsupported`gemeldet. Weder `resources/list` noch `tools/call` wird gesendet. | Übung: Nicht unterstützt und fehlgeschlagen erfordern unterschiedliche Lösungen |
| Ein Berechtigungsfehler ist ein Fehlschlag, niemals ein Grund für ein Downgrade > ein verweigerter tools/Aufruf gilt als fehlgeschlagen, und die Sitzung bleibt bei 2026-07-28 | `-32010` bei `tools/call` lautet `failed`, die Protokollgeneration bleibt `modern`, und kein `initialize` wird gesendet. Mit dem Token ist der Aufruf `ok`. | Übung: Zugangsdaten korrigieren, niemals ein Downgrade durchführen |
| Ein Berechtigungsfehler ist ein Fehlschlag, niemals ein Grund für ein Downgrade > Der Auto-Modus von SDK 2.4.0 interpretiert eine verweigerte stdio-Sondierung als veraltet und sendet initialize | Mit `--guard-discover`erhält die Sondierung `-32010`, und `'auto'` sendet trotzdem `initialize` . Zeichnet das SDK-Verhalten auf. | stdio, wörtlich genommen: „jeder andere Fehler ... der Server ist veraltet“ |
| Ein Berechtigungsfehler ist ein Fehlschlag, niemals ein Grund für ein Downgrade > Die Schutzprüfung des Labors verhindert initialize nach einer verweigerten stdio-Sondierung | `refusePermissionFallback()` weist mit `connect()` ab, bevor `PermissionDeniedError` gesendet wird `initialize` gesendet wird. | Übung: die bewusste Abweichung des Labors vom Wortlaut |
| Ein Berechtigungsfehler ist ein Fehlschlag, niemals ein Grund für ein Downgrade > Auch der Pin-Modus verhindert initialize nach einer verweigerten stdio-Sondierung | Der Pin-Modus lehnt mit `EraNegotiationFailed`ab, und nur `server/discover` wurde gesendet. | Versionierung wie oben: deterministisch fehlschlagen |
| Strukturierter Inhalt, der das Ausgabeschema verletzt > wird vom Client abgelehnt und als fehlgeschlagen gemeldet (modern, legacy) | Mit `--bad-output`, `callTool()` wirft `ProtocolError` `-32602` „Strukturierter Inhalt entspricht nicht dem Ausgabeschema“, in beiden Epochen. Der fehlerhafte Inhalt wurde übermittelt, also wurde das Tool ausgeführt. | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Server **MÜSSEN** bereitstellen, die diesem Schema entsprechen“ und „Clients **SOLLTEN** strukturierte Ergebnisse anhand dieses Schemas validieren“ |
| Strukturierter Inhalt, der das Ausgabeschema verletzt > wird von SDK 2.4.0 nicht überprüft, wenn callTool() ausgeführt wird, bevor listTools() | Ohne ein früheres `listTools()`, `callTool()` gibt den fehlerhaften Inhalt ohne Fehler zurück. Dokumentiert das SDK-Verhalten. | Wie oben |

## Beobachtetes SDK-Verhalten

Diese Ergebnisse stammen aus den Testläufen am 2026-12-05 mit SDK 2.4.0, Node.js 26.14.0
und Python 3.13.14 unter Windows.

- **Die stdio-Sonde läuft in einem Geschwisterprozess.** Die Basisklasse
  `StdioClientTransport` führt die Sonde in einem kurzlebigen zweiten Prozess aus, sodass deine
  Sitzungsspur nie `server/discover`. Verwende eine Unterklasse wie
  `InPlaceStdioClientTransport`, wenn du die Sonde in derselben Spur benötigst.
- **Authentifizierung über HTTP wählt nie eine Ära aus.** Ein 401 liefert
  `SdkHttpError(ClientHttpAuthentication)` und ein nacktes 403 liefert
  `SdkHttpError(ClientHttpForbidden)`. Ein 403 mit
  `error="insufficient_scope"` liefert `InsufficientScopeError` stattdessen: Der
  Scope-Eskalationspfad des Transports wirft es, wenn du keinen
  OAuth-Anbieter konfiguriert hast, und der Fehler erreicht `connect()` unverändert. Fange beide ab, wenn
  du 403 behandelst. Das Python-SDK 2.3.0 fällt bei einem nackten 401 zurück; das TypeScript-SDK
  2.4.0 tut das nicht.
- **Ein Berechtigungsfehler bei der stdio-Sonde wählt eine Ära aus.** `'auto'`
  behandelt `-32010` wie jeden anderen nicht erkannten Fehler und sendet `initialize`.
  Das entspricht dem Wortlaut der stdio-Regel, verbirgt aber das eigentliche Problem.
  Verwende den Pin-Modus oder eine Schutzvorrichtung wie `refusePermissionFallback()`.
- **Die Ausgabevalidierung benötigt einen aufgewärmten Cache.** `callTool()` prüft
  `structuredContent` gegen den `outputSchema` der durch einen früheren
  `listTools()`zwischengespeichert wurde, in beiden Epochen. Ohne diesen Aufruf wird nicht validiert. Deshalb
  das `tryTool()` listet zuerst die Tools auf.
- **Ein nicht erreichbarer stdio-Peer erreicht `initialize`.** Stille bei der stdio-Sonde
  bedeutet legacy, also `'auto'` sendet `initialize` und läuft dann mit
  `RequestTimeout`in einen Timeout. Übergib `{ timeout }` an `connect()` um diese Wartezeit zu begrenzen.

## Nicht abgedeckt

**NICHT VERIFIZIERT:**

- **Linux und macOS.** Die Suite lief nur unter Windows. Die Beispiel-CI führt sie unter
  Linux aus, und bisher hat kein CI-Lauf sie ausgeführt.
- **Der `-32022` Korrektur-Retry.** Die Python-Suite prüft, dass ein Client
  nach `-32022`noch einmal mit einer gemeinsamen Version versucht. Dieser Port tut das nicht, weil
  dafür zuerst eine unbekannte Version anbieten müsste. Die
  `supportedProtocolVersions` Option des SDK könnte das ermöglichen, wurde aber nicht ausprobiert.
- **`-32020` und `-32021` bei der Sonde.** Kein eingefrorener Peer sendet sie, daher wurde die
  Behandlung durch das SDK nicht getestet.
- **Öffentlich `npm ci`.** Die Lockdatei enthält den internen npm-Proxy, den die
  anderen eingecheckten Lockdateien verwenden. `npm ci` aus der öffentlichen Registry wurde nicht
  ausgeführt.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->