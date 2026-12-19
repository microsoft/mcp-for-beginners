# Old-Peer-Übung in Java

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist die Java-Version der Old-Peer-/Modern-Peer-Übung. Sie
verbinden das offizielle
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
mit denselben eingefrorenen Peers, die die [Python-Lösung](../python/README.md) verwendet,
und weisen anschließend anhand der übertragenen Daten nach, welche Protokollrevision ausgeführt wurde. Behandelt werden nur Kernfunktionen
Für Java gibt es keine Erweiterungsübungen.

Java SDK 2.2.0 führt kein automatisches Fallback durch. Sein moderner Client
(`io.modelcontextprotocol.modern.client`) spricht nur 2026-07-28 und sendet niemals
sondern sendet `initialize`. Sein Legacy-Client (`io.modelcontextprotocol.client`)
spricht die Revisionen von 2025 und beginnt immer mit `initialize`. Keiner von beiden
wechselt zum jeweils anderen. Daher macht diese Lösung den Downgrade zu einer expliziten,
optionalen Entscheidung, und die Tests zeigen, dass ein Client, der 2026-07-28 voraussetzt,
bei einem alten Peer lautstark fehlschlägt, anstatt unbemerkt 2025-11-25 auszuführen.

Lies zuerst die [Lektion](../../README.md) und die
[Java-Migrationskarte](../../cards/java.md) . Sie erklären die Regeln, die diese
Testsuite überprüft.

## Voraussetzungen

- Temurin JDK 25 (getestet mit 25.0.5.1+2) und Maven 3.9.x (getestet mit
  3.9.11).
- Python 3.10 oder höher in deinem `PATH` als `python`. Die Peers verwenden nur die
  Python-Standardbibliothek, du musst dafür also nichts installieren. Wenn dein
  Interpreter anders heißt, setze die `PYTHON` Umgebungsvariable, zum
  Beispiel `$env:PYTHON = "python3"`.

Das Projekt legt `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 für Protokollierung und JUnit 6.1.3 fest.

## Tests ausführen

In diesem Ordner:

```powershell
mvn -B -ntp verify
```

Erwarte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` und
`BUILD SUCCESS` in etwa 20 Sekunden. Jeder Test startet seinen eigenen Peer-Prozess
und beendet ihn, wenn der Test abgeschlossen ist. Um eine einzelne Klasse auszuführen, füge
`-Dtest=SilentDowngradeTest`.

Der Lauf gibt absichtlich auch einige SDK-Protokollzeilen aus. Diese sind zu erwarten:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: Ein Legacy-Peer hat auf die Abfrage mit `{}`.
- `Ignoring a malformed message from the server` und
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  dem fehlerhaften Peer geantwortet, wie vom modernen und anschließend vom Legacy-Transport beobachtet.
- `Tool call result validation failed`: Der Legacy-Client weist
  `--bad-output`.
- `MCP server process failed with code 1`zurück: Windows meldet diesen Exitcode
  wenn der Legacy-Client einen Peer anhält.

## So funktioniert die Testsuite

Die Testsuite enthält keinen MCP-Server. Die Tests starten die Python-Peers
aus `../python` mit `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Beschreibung |
| --- | --- |
| `auth_error_peer.py` | Ein strikter stdio-Server für 2026-07-28. `get_forecast` benötigt `WEATHER_TOKEN=let-me-in`, andernfalls gibt er `-32010`zurück. Er antwortet `initialize` mit `-32022`. Mit dem Token ist es der moderne Peer. |
| `legacy_peer.py` | Ein eingefrorener stdio-Server für 2025-11-25. `--discover-error` wählt aus, wie er antwortet `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, oder bleibt stumm. |
| `broken_peer.py` | Ein inaktiver Peer, der stumm bleibt oder fehlerhafte Daten schreibt. |
| `http_peer.py` | Ein eingefrorener Streamable-HTTP-Server für 2025-11-25, der `server/discover` mit 400, 401 oder 403 antwortet. |
<!-- markdownlint-enable MD013 -->

Die Klassen in `src/main/java/com/microsoft/mcp/sample/migration` übernehmen die Arbeit des
Labs:

- `Negotiator` ist die Verbindungsrichtlinie. Sie fragt mit `server/discover`
  über den modernen Client ab und ermittelt anhand der Antwort die Ära. Sie greift
  nur dann auf den Legacy-Client zurück, wenn `Options.allowLegacy()` wahr ist.
  `Options.strict()` führt niemals ein Fallback durch.
- `RecordingTransport` und `RecordingLegacyTransport` umschließen die SDK-eigenen
  Transporte und zeichnen jede JSON-RPC-Nachricht in einem `WireTrace`.
- `RevisionProof.prove()` ermittelt allein anhand der Aufzeichnung, welche Revision ausgeführt wurde.
  `requireModern()` löst einen Fehler aus, `SilentDowngrade` sofern die Aufzeichnung nicht eine
  erfolgreiche `server/discover` und dass jede spätere Anfrage `2026-07-28`
  in `_meta`enthielt. Verwende dies als CI-Schutz.
- `Exercise.tryTool()` und `tryResources()` geben ein `Outcome`:
  `unsupported` zurück, wenn der Peer keine Funktion oder kein Tool bekannt gibt
  (wird nichts gesendet), `failed` wenn eine Anfrage gesendet wurde und fehlschlug, oder `ok`.
- `NegotiationException` hat eine Unterklasse für jedes Ergebnis der Richtlinie:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, und `SilentDowngrade`. Die Tests überprüfen den Typ und nicht nur,
  dass etwas fehlgeschlagen ist.

### So werden die übertragenen Daten aufgezeichnet

Beide SDK-Clients akzeptieren einen Transport, den du erstellst und übergibst. Der moderne Client
`McpClientTransport` hat eine Methode, `exchange()`sodass `RecordingTransport`
jede Anfrage aufzeichnet, bevor sie an den eigentlichen Transport übergeben wird, und
jede eingehende Nachricht aufzeichnet. `RecordingLegacyTransport` macht dasselbe
für den Legacy-Client und dessen `sendMessage()` und `connect()` Methoden.

Jede vom Client gesendete Nachricht durchläuft den Wrapper, daher ist die Liste der gesendeten
Methoden vollständig. Wenn ein Test feststellt, dass der Client genau
`server/discover`, `tools/list`und `tools/call`gesendet hat, beweist das, dass keine
`initialize` gesendet wurde. Der Peer muss dabei nicht mitspielen.

## Was jeder Test nachweist

Testnamen werden als `Class.method`angezeigt. Jede Klasse entspricht der Python-Klasse
in [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) deren Name mit
`Tests` statt mit `Test`endet. Zum Beispiel entspricht `StdioCompatibilityTest` der Klasse
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Was nachgewiesen wird | Regel |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Beim modernen Peer handelt ein strikter Client `2026-07-28`aus. Der Client sendet genau `server/discover`, `tools/list`, `tools/call`, also keine `initialize`. `structuredContent` entspricht der `outputSchema`und `requireModern()` ist erfolgreich. | Ein Client für beide Ären "**SOLLTE** mit `server/discover` abfragen, bevor er eine andere Anfrage sendet ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Ein `-32022` mit `2026-07-28` führt dazu, dass das SDK `server/discover` es einmal erneut versucht. Das Ergebnis ist modern, ohne Fallback, selbst wenn Legacy erlaubt ist. Verwendet einen Stub-Transport. | Der Client **SOLLTE** eine gemeinsam unterstützte Version aus der `supported` Liste auswählen und die Anfrage erneut versuchen ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Ein `-32022` das nur `2099-01-01` aufführt, löst einen Fehler aus `NoMutualVersion`, selbst wenn Legacy erlaubt ist. Verwendet einen Stub. | Versionierung: „oder dem Benutzer einen Fehler anzeigen, wenn keine kompatible Version existiert“; stdio: „Nicht **auf** zurückfallen `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` und `-32021` lösen einen Fehler aus `ModernPeer`. Verwendet einen Stub. | „ein erkannter moderner JSON-RPC-Fehler ... weist auf einen modernen Server hin“ ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, und `{}` greifen alle zurück auf `initialize` bei `2025-11-25` wenn Legacy erlaubt ist. Die Aufzeichnung ist `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, und `requireModern()` weist es zurück als `legacy`. | Das Fallback **DARF NICHT** an einen bestimmten Fehlercode gebunden sein (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Keine Antwort innerhalb des 1-Sekunden-Abfragezeitlimits führt bei entsprechender Freigabe zum Fallback. Ein strikter Client löst den Fehler `DowngradeRefused` („keine Antwort auf server/discover innerhalb von 1 s“) stattdessen aus. | „antwortet nicht innerhalb eines angemessenen Zeitlimits: Der Server ist Legacy“ (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Bei einem stummen oder fehlerhaften Peer wird innerhalb von 7 Sekunden ein Fehler ausgelöst `PeerUnavailable` , auch nach einem Fallback. Die Aufzeichnung bleibt `unproven`. | Praxis: Jedes Warten begrenzen |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Ein strikter Client mit `legacy_peer` (`-32601` und `-32000`) löst einen Fehler aus `DowngradeRefused` mit der Meldung „server/discover fehlgeschlagen mit -32601 (Methode nicht gefunden). Der Peer könnte ein Server für 2025-11-25 sein, aber dieser Client setzt 2026-07-28 voraus und führt kein Fallback auf initialize durch.“ Nur `server/discover` wurde gesendet. | Moderner Client mit Legacy-Server: „Bei stdio **SOLLTE** der Client zuerst `server/discover` senden, um deterministisch fehlzuschlagen; anschließend zeigt der Client dem Benutzer einen aussagekräftigen Fehler an“ ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Ein einfacher moderner Client ohne Abfrage sendet `tools/call` an `legacy_peer`. Der Peer verarbeitet sie nach den Regeln von 2025, und das SDK gibt die Vorhersage fehlerfrei zurück. Nur `requireModern()` bemerkt: „Die Aufzeichnung zeigt unbewiesen: Anfragen wurden beantwortet, aber weder ein Handshake noch eine Ermittlung war erfolgreich.“ | „Eine Abfrage wird weiterhin **EMPFOHLEN**: Einige Legacy-Server ... würden eine nicht eindeutig einer Ära zuzuordnende Methode verarbeiten (wie `tools/call`) nach Legacy-Semantik“ (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Der Legacy-Client des SDK sendet `initialize` und `notifications/initialized` und erhält `2025-11-25`. 2025 erhältst du nur, wenn du dieses Paket auswählst. `requireModern()` weist die Aufzeichnung weiterhin zurück als `legacy`. | Praxis: Den Downgrade als bewusste Entscheidung sichtbar machen |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Eine Aufzeichnung, in der sowohl `server/discover` als auch `initialize` erfolgreich waren, beweist `conflict`, und `requireModern()` weist sie zurück. | Praxis: Die Aufzeichnungsprüfung des Labs |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` bei der Abfrage (`--guard-discover`) löst einen Fehler aus `PermissionDenied`, selbst wenn Legacy erlaubt ist. | Die bewusste Abweichung des Labs vom Wortlaut der Spezifikation; siehe [Festlegen, wann ein Fallback ausgeführt wird](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Ohne das Token bleibt die Ära modern, und `get_forecast` ist `failed` mit „JSON-RPC-Fehler -32010: Zugriff verweigert: Setze WEATHER_TOKEN". `requireModern()` ist weiterhin erfolgreich. | Praxis: Zugangsdaten korrigieren, niemals ein Downgrade durchführen |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 und 403 bei der Abfrage lösen einen Fehler aus `PermissionDenied`, und nur `server/discover` wurde gesendet. Das SDK `McpHttpStatusException` behält die `WWW-Authenticate` Challenge (`resource_metadata=` oder `insufficient_scope`). | Praxis: 401 und 403 kommen von der [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nicht von der Versionierung. |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Ein leerer 400-Response führt dazu, dass ein strikter Client einen Fehler auslöst `DowngradeRefused`. Wenn Legacy erlaubt ist, wechselt der Legacy-HTTP-Client bei derselben URL zurück, und `get_forecast` funktioniert ganz ohne Anmeldedaten. Deshalb ist das Fallback standardmäßig deaktiviert. | „Bei `400 Bad Request`sollte der Client **SOLLTE** den Antworttext prüfen, bevor er zurückfällt“; „Wenn der Text leer oder kein erkannter moderner JSON-RPC-Fehler ist, zurückfallen auf `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Gültig `structuredContent` ist `ok` in beiden Epochen. | „Server **MÜSSEN** strukturierte Ergebnisse bereitstellen, die diesem Schema entsprechen“ ([Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Bei `--bad-output`gibt der moderne Client den fehlerhaften Inhalt ungeprüft zurück, sodass `Exercise` ihn validiert und meldet `failed` („Ungültiger strukturierter Inhalt: ...“). Der Legacy-Client weist ihn selbst zurück („Tool-Aufrufergebnis-Validierung fehlgeschlagen“). Der fehlerhafte Inhalt wurde übertragen, also wurde das Tool ausgeführt. | „Clients **SOLL TEN** strukturierte Ergebnisse anhand dieses Schemas validieren“ (Tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | In beiden Epochen werden `resources` und das `get_alerts` Tool `unsupported`. Nach dem Verbinden wird als einzige Anfrage `tools/list`gesendet; weder `resources/list` noch `tools/call` wird übermittelt. | Praxis: Nicht unterstützt und fehlgeschlagen erfordern unterschiedliche Maßnahmen; siehe [Nicht unterstützt ist nicht fehlgeschlagen](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Die Java-Trace-Sicherung stimmt bei den Transkripten in `../python/traces`: `before` überein `legacy` bei `2025-11-25`, `after` besteht `requireModern()` ohne `initialize`und `fallback` ist `legacy` nach einer `-32601` Probeantwort. | Praxis: Jede Sprache anhand desselben Transkripts prüfen |
<!-- markdownlint-enable MD013 -->

## Beobachtetes SDK-Verhalten

Diese Ergebnisse stammen aus Testläufen am 2026-12-05 mit Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 und Python 3.13.14 unter Windows.

- **Kein automatisches Fallback.** Der moderne Client sendet niemals `initialize`, und
  du kannst seine Versionsliste nicht ändern: Die `protocolVersions()` Builder-Methode
  ist package-private (`McpClient.java` L165), und die Liste ist standardmäßig auf
  `[2026-07-28]` (L91). Der Legacy-Client sendet immer `initialize`. Um
  beide Epochen zu unterstützen, wählt dein Code den Client, wie `Negotiator` es auch tut.
- **Keine automatische Prüfung.** Der moderne Client ruft `server/discover` nur auf, wenn
  du `discover()`aufrufst. Ohne diese Methode kann ein Aufruf an einen alten Peer erfolgreich sein
  ohne dass es auffällt, wie `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` zeigt.
- **Ein fehlendes `resultType` gilt als `complete`.** Die Antwort von 2025 enthält kein
  `resultType`, und der moderne Client akzeptiert sie. Die
  [Java-README zu Lektion 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  beschreibt dieselbe Lücke.
- **Eine `{}` -Antwort wird als `DiscoverResult`.** Das SDK ergänzt Standardwerte
  und protokolliert eine Warnung. `Negotiator` prüft die unverarbeitete Antwort auf
  `supportedVersions`, daher `{}` gilt als Legacy.
- **Der moderne Client prüft nicht `outputSchema`.** `Exercise` validiert
  `structuredContent` mit dem eigenen `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Der Legacy-Client prüft `outputSchema`** wenn du
  `enableCallToolSchemaCaching(true)`aktivierst. Dann löst er
  `IllegalArgumentException` („Tool-Aufrufergebnis-Validierung fehlgeschlagen“). Bei
  aktiviertem Caching sendet er auch `tools/list` innerhalb von `initialize()`, weshalb
  der Fallback-Trace mit `tools/list`.
- **`-32022` wird einmal mit** der ersten Client-Version wiederholt, die
  die Liste des Fehlers `supported` enthält. Andernfalls löst der Client einen Fehler aus
  `McpException`. `-32021` kommt als `McpMissingClientCapabilityException`,
  eine Unterklasse von `McpException`.
- **HTTP-Fehler behalten ihre Details.** `McpHttpStatusException` hat
  `statusCode()`, `headers()`, und `body()`, sodass du die
  `WWW-Authenticate` Challenge lesen und den Authentifizierungsablauf starten kannst.
- **Der moderne stdio-Transport verwirft Zeilen, die kein JSON-RPC sind,**, daher wirkt ein
  fehlerhafter Peer wie ein stummer: Die Prüfung endet mit
  `McpTimeoutException`.
- **Ein stdio-Fallback startet den Peer neu.** Die beiden Clients verwenden keinen gemeinsamen
  Transport, daher startet der Legacy-Client einen neuen Prozess. Über HTTP
  verwendet er dieselbe URL erneut.

## Erwartungsgemäß nicht unterstützt

Diese Funktionen bietet Java SDK 2.2.0 nicht. Die Tests behandeln sie als
erwartet, nicht als Fehler:

- **Ein automatischer Dual-Epochen-Modus.** Pythons `mode="auto"` und TypeScripts
  `versionNegotiation: { mode: 'auto' }` haben kein Java-Gegenstück; der
  Nachweis findet sich unter [Beobachtetes SDK-Verhalten](#observed-sdk-behavior). Daher
  Pythons `test_sdk_auto_mode_downgrades_on_a_bare_401` hat kein Java-
  Gegenstück: Es gibt keinen automatischen Modus für ein Downgrade.
- **Eine Protokollversion auf dem modernen Client auswählen.**
- **Ausgabeschema-Validierung auf dem modernen Client.** `Exercise` erledigt das.
- **Ein fehlendes `resultType`.** ablehnen Das dekodierte Ergebnis gibt nicht an
  , ob das Feld fehlte; daher ist die Trace-Sicherung die einzige Prüfung.
- **Erweiterungen, einschließlich Tasks.** Siehe die
  [Karte](../../cards/java.md#tier-and-extensions).

## Das offizielle SDK, nicht LangChain4j

Diese Testsuite verwendet `io.modelcontextprotocol.sdk:mcp`, das offizielle Java-SDK, unter
der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk). LangChain4j ist nicht
das offizielle MCP-SDK, und ein LangChain4j-Beispiel belegt keine Konformität zum Stand vom 2026-07-28.
Spring AI 2.1.0 basiert auf dem offiziellen SDK, bleibt aber beim
Legacy-Protokoll, sofern du nicht `protocol: MODERN`festlegst; siehe die
[Karte](../../cards/java.md#choose-the-library).

## NICHT VERIFIZIERT

- **Beispiel-CI.** Der Ordner ist in `.github/samples.json`registriert, und
  `python .github/scripts/samples_ci.py --run` wurde lokal mit (19 Tests).
  bestanden. Es wurde noch nicht in GitHub Actions ausgeführt. Der Maven-Job benötigt Python auf dem
  Runner, um die Peers zu starten.
- **macOS und Linux.** Es wurde nur unter Windows ausgeführt. Die Peers und Timeouts sind nicht
  betriebssystemabhängig, aber die Protokollzeilen können abweichen.
- **Spring AI `protocol: MODERN`.** Die Testsuite verwendet das SDK direkt.
- **`-32022`, `-32020`, und `-32021` von einem echten Peer.** Kein festgeschriebener Peer sendet
  sie, daher verwenden diese Tests einen Stub-Transport.
- **HTTP 5xx, 405, 3xx und HTTP-Timeouts.** `Negotiator` behandelt sie als einen
  Ausfall (`PeerUnavailable`), aber kein festgeschriebener Peer sendet sie, daher
  deckt kein Test sie ab.
- **Die fehlerhafte Zeile im Trace.** Der moderne stdio-Transport verwirft sie
  bevor `RecordingTransport` sie sieht, daher kann der Trace sie nicht zeigen.
- **`modern_peer.py`.** Es benötigt das Python-SDK. Diese Testsuite verwendet die
  Standardbibliothek `auth_error_peer.py` mit dem Token als modernem Peer, daher
  musst du für Python nichts installieren.
- **Pythons weitere Prüfungen.** `RegistrationTests` überprüfen die Registrierung eines Python-Servers,
  `x-mcp-header` und
  `test_fresh_captures_match_the_committed_traces` zeichnen die Transkripte mit dem Python-SDK erneut auf
  . Diese Testsuite ist nur clientseitig und enthält weder das eine noch das andere.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->