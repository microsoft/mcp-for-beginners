# Einen November-Peer migrieren und das verwendete Protokoll nachweisen

> Diese Lektion behandelt die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ein SDK-Upgrade verrät dir nicht, welches Protokoll deine Verbindung verwendet. Ein
für 2026-07-28 entwickelter Client kann mit einem alten Server trotzdem über
2025-11-25 kommunizieren, ohne dass ein Fehler auftritt. In diesem Lab prüfst du alte und neue Peers,
greifst nur dann auf die November-Version zurück, wenn du das erlaubt hast, und zeichnest einen Wire-Trace auf,
der die tatsächlich verwendete Version belegt.

Stell dir einen Anruf vor, den du mit der Frage beginnst: „Sprichst du den neuen
Dialekt?“ Antwortet dein Gegenüber darin, machst du weiter. Sagt es: „Ja, aber nur
diese Versionen“, wählst du eine davon und bleibst beim neuen Dialekt. Ist dein Gegenüber
verwirrt oder antwortet nicht, wechselst du zum alten Dialekt, aber nur, wenn du das
darfst. Und wenn es sagt: „Du darfst diese Nummer nicht anrufen“,
wechselst du nicht den Dialekt. Du holst dir die Erlaubnis.

## Lernziele

- Eine 2025-11-25-Verbindung auf der Leitung mit einer 2026-07-28-Verbindung vergleichen.
- Mit `server/discover` prüfen und alle in der Spezifikation definierten Ergebnisse behandeln.
- Einen Client, der 2026-07-28 voraussetzt, mit einer deutlichen Fehlermeldung beenden, statt ein Downgrade durchzuführen.
- Berechtigungsfehler aus der Fallback-Logik heraushalten.
- Eine nicht unterstützte Funktion anders melden als eine fehlgeschlagene.
- Die Migrationsunterschiede für Python, TypeScript, C#, Java und Rust ermitteln und
  jede Sprache anhand desselben Wire-Transkripts prüfen.

## Voraussetzungen

Schließe zuerst [zustandslose Anfragen und explizite Handles](../17-stateless-core/README.md)
ab. Dort werden `server/discover`, `_meta`pro Anfrage und das gemeinsame
Wire-Transkript eingeführt, das dieses Lab wiederverwendet.

| Sprache | Laufzeit | Festgelegtes SDK | Anleitungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-Lösung](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# Lösung](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-Lösung](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-Lösung](solution/java/README.md) |

Das Lab läuft offline. Jeder Peer ist ein lokaler Prozess; Cloud-Ressourcen und
Zugangsdaten sind nicht erforderlich. Python ist der Hauptpfad, und die eingefrorenen Python-Peers
in [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) dienen allen Sprachen. Die Lösungen für TypeScript,
C#, Rust und Java steuern dieselben Peers mit ihrem jeweiligen SDK und
zeichnen ihren eigenen Trace auf. Das Java SDK 2.2.0 hat keinen automatischen Fallback, daher macht die Java-
Lösung das Downgrade zu einer expliziten Entscheidung. Jede Sprache erhält außerdem eine
[Migrationskarte](#language-deltas). Go dient nur als Referenzhinweis.

## Was sich zwischen den Versionen geändert hat

Das [Änderungsprotokoll zu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
entfernt den `initialize` Handshake und Sitzungen (SEP-2575, SEP-2567). Diese
Zeilen zeigen die auf der Leitung sichtbaren Änderungen:

| | 2025-11-25 (vorher) | 2026-07-28 (nachher) |
| --- | --- | --- |
| Beginn | `initialize`, dann `notifications/initialized` | Optionale `server/discover` Prüfung |
| Wo die Version steht | Im Handshake, einmal pro Verbindung | In `_meta` bei jeder Anfrage |
| Serveridentität | `serverInfo` im `initialize` Ergebnis | `io.modelcontextprotocol/serverInfo` im Ergebnis `_meta` |
| Zustand | Eine Sitzung pro Verbindung (`Mcp-Session-Id` bei HTTP) | Keiner; jede Anfrage steht für sich ([Lebenszyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Ergebnisse | Einfache Ergebnisobjekte | Enthalten `resultType`, beispielsweise `"complete"` (SEP-2322); Listenergebnisse enthalten außerdem `ttlMs` und `cacheScope` (SEP-2549) |
| Versionskonflikt | Der Server wählt in seiner Antwort eine Version | `-32022` `UnsupportedProtocolVersionError` mit `data.supported` ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

In Python ist die Änderung am Server gering. `MCPServer` ersetzt `FastMCP`, und derselbe
Prozess akzeptiert weiterhin den Handshake eines alten Clients. Deshalb hat ein Server,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), sowohl die vorherigen
als auch die nachfolgenden Traces erzeugt:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Bei der Änderung am Client können sich Downgrades verbergen. Von Hand erstellte Schichten sprechen mit
SDK 2.3.0 weiterhin 2025-11-25. `Client` prüft standardmäßig:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Die [Python-Karte](cards/python.md) enthält den vollständigen Vorher-nachher-Vergleich mit der
Modustabelle und den aufgezeichneten Traces.

## Die Leitung lesen: vorher, nachher und Fallback

Dies ist das kommentierte Transkript des Labs. Es basiert auf den drei eingecheckten
Traces in [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Jede `→` - oder `←`
-Zeile ist eine kompakt dargestellte JSON-RPC-Nachricht; `…` kennzeichnet gekürzte Felder.
`→` steht für Client an Server und `←` für Server an Client.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Die Trace-Dateien enthalten auch `event` -Einträge wie `probe` und `negotiated`.
Das sind Notizen des Clients, keine Nachrichten auf der Leitung. `prove_revision()` ignoriert
sie und bestimmt die Protokollgeneration allein anhand der Nachrichten.

> [!TIP]
> Dieses Transkript ist zum Lesen gedacht. Das maschinell geprüfte Transkript ist
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) in der
> Grundlektion zu zustandslosen Anfragen. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> spielt es gegen den Server einer beliebigen Sprache ab, wie gezeigt in
> [Jede Sprache anhand eines Transkripts prüfen](#check-every-language-against-one-transcript).

## Entscheiden, wann ein Fallback erfolgt

Die [Regeln zur Abwärtskompatibilität von stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
besagen, dass ein Client, der beide Generationen unterstützt, **SOLLTE** mit `server/discover`
vor jeder anderen Anfrage prüfen. Das Ergebnis bestimmt die Protokollgeneration:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Der Fallback **DARF NICHT** an einen bestimmten Fehlercode gebunden sein, denn ältere
Server beantworten eine unbekannte Anfrage vor`initialize` mit „implementierungsdefinierten
Fehlern (häufig `-32601` oder `-32602`) oder gar nicht“
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-Ergebnisse

| Ergebnis der Prüfung | Vorgabe der Spezifikation | In diesem Lab: `negotiate()` | SDK 2.3.0: `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Eine Version auswählen aus `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` mit einer gemeinsam unterstützten Version | Modern. Eine aufgeführte Version verwenden; nicht zurückfallen. | Versucht es mit dieser Version noch einmal | Versucht es noch einmal | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ohne gemeinsam unterstützte Version | Modern. Nicht zurückfallen. | `NoMutualVersionError` | Löst einen Fehler aus, wenn `supported` nur moderne Versionen aufführt; andernfalls wird zurückgefallen | `test_no_mutual_version_never_falls_back` |
| `-32020` oder `-32021` | Erkannte moderne Fehler weisen auf einen modernen Server hin | `ModernPeerError` | Fällt zurück | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, einem anderen Fehler oder einem Ergebnis, das kein `DiscoverResult` | Legacy. Zurückfallen. | Fällt nur zurück, wenn es erlaubt ist | Fällt zurück | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Keine Antwort innerhalb eines Zeitlimits | Legacy. Zurückfallen. | Fällt nur zurück, wenn es erlaubt ist; das Zeitlimit kann injiziert werden | Fällt nach 10 Sekunden zurück | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Berechtigungsfehler (`-32010`, ein implementationsdefinierter Code, den dieses Lab verwendet) | Nach dem Wortlaut „jeder andere Fehler“, also Legacy | `PermissionDeniedError`; fällt niemals zurück | Fällt zurück | `test_permission_error_on_the_probe_never_falls_back` |

Die SDK-Spalte stammt aus `negotiate_auto` in
`mcp/client/_probe.py` (L52-114). Das SDK versucht es bei einer gemeinsam unterstützten Version erneut `-32022` (L72-77)
und sendet `initialize` bei jedem anderen JSON-RPC-Fehler (L80-81). Sein Prüf-
zeitlimit ist `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Die Berechtigungszeile ist die eine bewusste Abweichung dieses Labs vom Wortlaut der
Spezifikation. Die
[Versionsseite](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
sagt, dass alles außer einem erkannten modernen Fehler „auf einen Legacy-
Server hinweist“. Das Lab wertet einen Berechtigungsfehler als Hinweis weder in die eine noch in die andere Richtung
und bricht ab. Das ist für einen Client immer möglich: Ein ausschließlich moderner Client schlägt hier
ohnehin fehl, und eine `initialize` ohne Berechtigung gesendete Anfrage löst das Berechtigungsproblem nicht
.

### Ergebnisse mit Streamable HTTP

Bei HTTP kann ein Client für beide Versionen **VERSUCHEN,** zuerst eine moderne Anfrage zu senden. Bei
`400 Bad Request`sollte er **den Antworttext** prüfen: Ein erkannter moderner Fehler
bedeutet, dass die Anfrage erneut versucht oder korrigiert werden sollte; ein leerer oder nicht erkannter Antworttext bedeutet, dass
zurückgefallen werden sollte
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Antwort | Dieses Lab | Test |
| --- | --- | --- |
| 400 mit leerem Antworttext | Kandidat für Legacy. Fällt nur zurück, wenn es erlaubt ist. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 oder 403 | `PermissionDeniedError`, auch wenn Legacy erlaubt ist | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx oder ein Zeitlimit | `PeerUnavailableError`. Ein Ausfall ist kein Hinweis auf die Version. | Durch den Richtliniencode abgedeckt; kein eingefrorener Peer |

Die HTTP-Regel bezieht sich auf `400` Antworttexte. Ein `401` oder `403` stammt von der
[Autorisierung,](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
nicht von der Versionierung; daher wertet das Lab dies niemals als Hinweis auf eine Version. Die Prüf-
richtlinie des TypeScript-SDKs trifft dieselbe Entscheidung. Die Version 2.3.0 des SDKs `mode="auto"` tut das nicht: Über HTTP wird
ein einfaches 401 zu einem JSON-RPC-Fehler, und der Client stuft auf eine ältere Version zurück.
`test_sdk_auto_mode_downgrades_on_a_bare_401` hält dieses Verhalten fest, damit du
sehen kannst, warum das Lab es umschließt.

> [!IMPORTANT]
> Ein durch ein fehlendes Token verursachtes Zurückstufen verbirgt das eigentliche Problem. Der Client
> verbindet sich mit 2025-11-25 und schlägt später fehl oder funktioniert mit weniger Funktionen, und
> niemand überprüft die Zugangsdaten. Berechtigungsfehler sollten ausgelöst werden, bevor du die
> Version in Betracht ziehst.

## Ein stilles Zurückstufen fehlschlagen lassen

Die Kompatibilitätsmatrix der Spezifikation besagt, dass ein ausschließlich moderner Client mit einem Legacy-
Server fehlschlägt und der Client **SOLLTE** zuerst eine Prüfung durchführen, damit der Fehler
deterministisch auftritt und „dem Benutzer eine umsetzbare Fehlermeldung angezeigt wird“
([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Das Lab setzt dies auf zwei Arten durch:

1. **Beim Verbindungsaufbau.** `negotiate(allow_legacy=False)` löst
   `DowngradeRefusedError` einen Fehler aus, wenn die Prüfung Legacy meldet.
2. **Aus dem Trace.** `require_modern(records)` löst einen Fehler aus `SilentDowngradeError`
   sofern auf der Leitung kein erfolgreicher `server/discover` und jede spätere
   Anfrage `2026-07-28` enthält `_meta`nicht. Verwende dies als CI-Prüfung.

`test_client_requiring_modern_fails_loudly_on_old_peer` deckt beides ab.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` zeigt
warum die zweite Prüfung wichtig ist: `Client(mode="2026-07-28")` sendet keine Prüfung, daher
führt der alte Peer die `tools/call` aus, bevor das SDK die Antwort zurückweist. Der Trace
zeigt, dass der Aufruf ausgeführt wurde, und `require_modern` kennzeichnet ihn.

## Nicht unterstützt ist nicht fehlgeschlagen

Wenn ein Peer eine Funktion nicht ankündigt oder ein Tool nicht aufführt, meldet das Lab
den Status `unsupported` und sendet nichts. Ein Ergebnis mit dem Status `failed` bedeutet, dass die Anfrage
gesendet wurde und etwas schiefging: ein JSON-RPC-Fehler, `isError`ein Zeitlimit
oder ein Ergebnis, das das `outputSchema`Schema des Tools verletzt. Dafür sind unterschiedliche Korrekturen nötig. Nicht unterstützt
bedeutet, dass du einen anderen Weg wählst. Fehlgeschlagen bedeutet, dass du den Fehler untersuchst.

Die [Tools-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
besagt, dass Server **MÜSSEN** strukturierte Ergebnisse zurückgeben, die dem Ausgabeschema
entsprechen, und Clients **SOLLTEN** sie validieren. SDK 2.3.0 validiert bei
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) und löst den Fehler „Vom Tool zurückgegebener strukturierter Inhalt ist ungültig“ aus (L1154). Das
meldet das Lab als `failed`, in beiden Versionen.

| Fall | Ergebnis | Test |
| --- | --- | --- |
| `structuredContent` entspricht `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` verletzt `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Legacy-Peer ohne die resources-Funktion | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Sprachunterschiede

Jedes SDK verwendet 2025-11-25 irgendwo weiterhin als Standard, sodass ein Upgrade allein
dazu führen kann, dass du bei der alten Revision bleibst. Diese Tabelle zeigt, was geändert werden muss. Jede Karte enthält
Details und Quellzeilen.

| Sprache | Vorher (Stil von 2025-11-25) | Nachher (2026-07-28) | Falle beim Zurückstufen | Quelle | Karte |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` mit `mode="auto"` oder `mode="2026-07-28"` | Über HTTP `mode="auto"` wird bei einem einfachen 401 zurückgestuft; bei einer festgelegten Version wird keine Prüfung gesendet | [Migration zu v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, Server und Core 2.4.0 sowie `@modelcontextprotocol/node` 2.1.2; `serveStdio()` oder `createMcpHandler()` mit `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Ein Standardwert `connect()` verwendet weiterhin den Handshake von 2025 | [Unterstützung für 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Zustandsbehaftetes HTTP; `ProtocolVersion` blieb auf einer früheren Revision | `ProtocolVersion = "2026-07-28"` bei Server- und Clientoptionen; `WithHttpTransport(o => o.Stateless = true)` | Ein nicht festgelegter Client fällt nach einem 5-Sekunden-`DiscoverProbeTimeout` zurück, das bei einem Kaltstart verpasst werden kann | [Version 2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` und `.client`, einschließlich des alten zustandslosen Servers | `io.modelcontextprotocol.modern.server.McpServer` und `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Das alte zustandslose Verhalten ist nicht 2026-07-28; Spring AI bleibt ohne die Einstellung beim alten Verhalten | [Version 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` mit `ClientLifecycleMode::Discover` oder `Auto`; `with_legacy_session_mode(false)` | `serve()` führt weiterhin `initialize` aus | [rmcp-Version 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go und Ruby sind keine Lernpfade in diesem Kurs. Die
[Referenzhinweise zu Go und Ruby](cards/reference-go-ruby.md) behandeln Go 1.9.0s
`StreamableHTTPOptions.Stateless` und den Subscription-Bus von Ruby 1.13.0.

> [!NOTE]
> Die Delta-Zeilen stammen aus den mit Tags versehenen Versionshinweisen und dem Quellcode jedes SDKs. Das
> gemeinsame Transkript unten wurde am 2026-12-04 in jeder Sprache ausgeführt. Jede Karte
> gibt an, welche ihrer anderen Snippets der Autor ausgeführt hat.

### Jede Sprache anhand eines Transkripts überprüfen

Der zustandslose Kernserver jeder Sprache spielt dieselben neun Schritte des
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) mit
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) erneut ab. Führe jedes aus
`03-GettingStarted/17-stateless-core/solution/<language>` aus:

| Sprache | Ordner | Build | Transkripttest | Hier ausführen |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ja: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` dann `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ja, mit einer stdio-Umgehungslösung (siehe unten) |
| C# | `dotnet` | `dotnet restore` dann `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ja: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ja: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ja: `Ran 1 test`, `OK` |

Die Befehle verwenden Windows-Pfade. Verwende unter macOS oder Linux Schrägstriche.
Ein Beispiel-CI-Lauf führt dasselbe Transkript für alle fünf Sprachen aus.

Das Transkript fand eine Abweichung im SDK. `serveStdio` des TypeScript-SDKs 2.4.0
prüft die Protokollversion nach der ersten modernen Anfrage nicht mehr, sodass eine
nicht unterstützte Version den Server erreichte, anstatt `-32022` zurückzugeben. Die
TypeScript-Lösung fügt eine gekennzeichnete Prüfung für jede Anfrage hinzu. Die
[TypeScript-Karte](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
erläutert dies.

Die [Kompetenzmatrix](capability-matrix.md) führt für jede Funktion und
Sprache den Test auf, der sie belegt, die Fälle, die erwartungsgemäß
nicht unterstützt werden, sowie den Grund, warum eine Zelle NICHT VERIFIZIERT ist.

Die optionale [datierte Remote-Beobachtung](remote-observations/README.md) zeigt,
warum diese Unterscheidung wichtig ist: Am 5. Dezember verweigerte Microsoft Learn die moderne
Erkennung, während eine separat ausgewählte Legacy-Verbindung 2025-06-18 aushandelte.
Die Aufzeichnungen ändern nichts am Juli-Ziel des Kurses. Das normale Labor bleibt offline.

## Stufen und Tools beantworten unterschiedliche Fragen

- **SDK-Stufen.** In der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk)
  sind Rust und Ruby Tier 1 und Java Tier 2. Eine Stufe garantiert keine
  Unterstützung für Erweiterungen: Auf der [SDK-Stufenseite](https://modelcontextprotocol.io/community/sdk-tiers)
  steht, dass Erweiterungen wie Tasks „für keine Stufe erforderlich sind“.
- **Drei Prüfungen, drei Fragen.** Eine Paketwiederherstellung beantwortet die Frage „Lassen sich die festgelegten
  Versionen auflösen?“ Ein Erfolg mit [Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
  beantwortet die Frage „Hat dieser Server diesem einen Client geantwortet?“ Ein bestandener
  [Upstream-Konformitäts](https://github.com/modelcontextprotocol/conformance)
  test beantwortet die Frage „Verhält sich der Server so, wie dieses Szenario es erwartet?“
  Conformance v0.1.16 wurde am 2026-03-27 veröffentlicht, vor der Revision 2026-07-28,
  also prüfe, ob ein Szenario die von dir angestrebte Revision abdeckt. Keine der
  drei Prüfungen verrät dir, welche Revision eine bestimmte Verbindung verwendet hat. Der Trace
  tut es.

## Das Labor ausführen

Installiere von [`solution/python`](solution/python/README.md) aus das festgelegte SDK
und probiere erst einen modernen, dann einen älteren Peer aus:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Erwartete Ausgabe:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Der zweite Befehl wird absichtlich mit Code 1 beendet. Die
[Python-Lösung](solution/python/README.md) führt die übrigen Peers auf: einen stillen,
einen fehlerhaften und einen, der mit einem Berechtigungsfehler ablehnt.

## Überprüfen

Führe in `solution/python` Folgendes aus:

```powershell
python -W error -m unittest -v test_migration
```

Erwarte `Ran 25 tests` und `OK`. Die Testsuite benötigt kein Netzwerk, und Tests,
die auf einen stillen Peer warten, bestehen nach einer Zeitüberschreitung von 0,5 Sekunden, statt zu schlafen. Sie
prüft außerdem Folgendes:

- Die festgeschriebenen Traces davor, danach und für den Fallback belegen 2025-11-25,
  2026-07-28 und einen absichtlichen Fallback, und eine neue Aufzeichnung stimmt mit ihnen überein
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 weist eine `x-mcp-header`-Annotation für einen `float`-Parameter zurück, wenn
  du das Tool registrierst (`test_x_mcp_header_is_validated_at_registration`).
  Die [Toolspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  erlaubt die Annotation nur für ganzzahlige, Zeichenfolgen- und boolesche Parameter.

Die [README der Python-Lösung](solution/python/README.md#verify) ordnet alle 25
Tests dem zu, was sie belegen.

## Herkunft der Quellen

- Spezifikation 2026-07-28:
  [Abwärtskompatibilität von stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Abwärtskompatibilität von Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [Lebenszyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  und das [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py` und
  `src/mcp/server/mcpserver/tools/base.py`. Die
  [Versionshinweise zu 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  beschreiben die Validierung von `x-mcp-header` zum Zeitpunkt der Registrierung (#3620).
- Die TypeScript-, C#-, Java-, Rust-, Go- und Ruby-Quellen sind in jeder
  [Karte](#language-deltas) aufgeführt.
- Die eingefrorenen Peers in `solution/python` verwenden für ihre
  übertragenen Bytes nur die Standardbibliothek, sodass ein SDK-Upgrade nicht ändern kann, was sie senden.

Kehren Sie zum [Lernpfad des Moduls](../README.md#your-learning-path) zurück.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->