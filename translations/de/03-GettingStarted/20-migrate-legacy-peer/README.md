# Einen November-Peer migrieren und nachweisen, welches Protokoll verwendet wurde

> Diese Lektion bezieht sich auf [die MCP-Spezifikation vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ein SDK-Upgrade verrät nicht, welches Protokoll deine Verbindung verwendet. Ein
für 2026-07-28 entwickelter Client kann trotzdem mit einem alten
Server über 2025-11-25 kommunizieren, ohne dass etwas fehlschlägt. In diesem Lab testest du alte und neue Peers, wechselst nur dann
zur November-Version zurück, wenn du dies zugelassen hast, und zeichnest einen Wire-Trace auf,
der belegt, welche Version verwendet wurde.

Stell dir einen Anruf vor, bei dem du mit der Frage beginnst: „Sprichst du den neuen
Dialekt?“ Wenn die Antwort ja lautet, machst du weiter. Wenn die Antwort lautet: „Ja, aber nur
diese Versionen“, wählst du eine davon und verwendest weiterhin den neuen Dialekt. Wenn dein Gegenüber
verwirrt ist oder nicht antwortet, wechselst du zum alten Dialekt, aber nur, wenn du dazu
berechtigt bist. Und wenn die Antwort lautet: „Du darfst diese Nummer nicht anrufen“,
wechselst du nicht den Dialekt. Du holst dir die Erlaubnis.

## Lernziele

- Vergleiche eine Verbindung mit 2025-11-25 mit einer Verbindung mit 2026-07-28 auf dem Wire.
- Teste mit `server/discover` und behandle alle in der Spezifikation definierten Ergebnisse.
- Lass einen Client, der 2026-07-28 voraussetzt, deutlich fehlschlagen, statt auf eine ältere Version zurückzustufen.
- Lass Berechtigungsfehler aus deiner Fallback-Logik heraus.
- Melde eine nicht unterstützte Funktion anders als eine fehlgeschlagene.
- Finde die Migrationsunterschiede für Python, TypeScript, C#, Java und Rust und
  gleiche sie mit einem gemeinsamen Wire-Transkript ab.

## Voraussetzungen

Schließe zuerst [zustandslose Anfragen und explizite Handles](../17-stateless-core/README.md)
ab. Dort werden `server/discover`, pro Anfrage `_meta`und das gemeinsame
Wire-Transkript vorgestellt, das dieses Lab wiederverwendet.

| Sprache | Laufzeit | Festgelegtes SDK | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-Lösung](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# Lösung](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-Lösung](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-Lösung](solution/java/README.md) |

Das Lab läuft offline. Jeder Peer ist ein lokaler Prozess, und Cloud-Ressourcen oder
Zugangsdaten sind nicht erforderlich. Der Hauptpfad ist Python, und die eingefrorenen Python-Peers
unter [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) bedienen alle Sprachen. Die TypeScript-,
C#, Rust- und Java-Lösungen steuern dieselben Peers mit ihrem jeweiligen SDK an und
zeichnen ihren eigenen Trace auf. Java SDK 2.2.0 bietet keinen automatischen Fallback, daher
nimmt die Java-Lösung die Rückstufung explizit vor. Jede Sprache erhält außerdem eine
[Migrationskarte](#language-deltas). Go dient nur als Referenzhinweis.

## Was sich zwischen den Versionen geändert hat

Das [Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
entfernt den `initialize` Handshake und die Sitzungen (SEP-2575, SEP-2567). Diese
Änderungen kannst du auf dem Wire sehen:

| | 2025-11-25 (vorher) | 2026-07-28 (nachher) |
| --- | --- | --- |
| Eröffnung | `initialize`, dann `notifications/initialized` | Optionale `server/discover` Probe |
| Wo sich die Version befindet | Im Handshake, einmal pro Verbindung | In `_meta` bei jeder Anfrage |
| Serveridentität | `serverInfo` im `initialize` Ergebnis | `io.modelcontextprotocol/serverInfo` im Ergebnis `_meta` |
| Zustand | Eine Sitzung pro Verbindung (`Mcp-Session-Id` bei HTTP) | Keiner; jede Anfrage steht für sich ([Lebenszyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Ergebnisse | Einfache Ergebnisobjekte | Enthalten `resultType`, zum Beispiel `"complete"` (SEP-2322); auch Listenergebnisse enthalten `ttlMs` und `cacheScope` (SEP-2549) |
| Versionskonflikt | Der Server wählt in seiner Antwort eine Version aus | `-32022` `UnsupportedProtocolVersionError` mit `data.supported` ([Versionsverwaltung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

In Python ist die Serveränderung geringfügig. `MCPServer` ersetzt `FastMCP`, und derselbe
Prozess akzeptiert weiterhin den Handshake eines alten Clients. Deshalb erzeugt ein Server sowohl
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)als auch die Nachher-Traces
unten:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Die Clientänderung ist der Ort, an dem sich Rückstufungen verbergen. Selbst erstellte Schichten verwenden weiterhin
2025-11-25 mit SDK 2.3.0. `Client` führt standardmäßig eine Probe durch:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Die [Python-Karte](cards/python.md) enthält das vollständige Vorher und Nachher, einschließlich der
Modustabelle und der aufgezeichneten Traces.

## Lies das Wire: vorher, nachher und Fallback

Dies ist das kommentierte Transkript des Labs. Es basiert auf den drei eingecheckten
Traces in [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Jede `→` oder `←`
Zeile ist eine kompakt dargestellte JSON-RPC-Nachricht, mit `…` bei gekürzten Feldern.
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

Die Trace-Dateien enthalten außerdem `event` Einträge wie `probe` und `negotiated`.
Das sind Notizen des Clients, keine Wire-Nachrichten. `prove_revision()` ignoriert
sie und ermittelt die Version ausschließlich anhand der Nachrichten.

> [!TIP]
> Dieses Transkript ist zum Lesen gedacht. Die maschinell geprüfte Version befindet sich
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) in der
> Lektion zum zustandslosen Kern. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> spielt es mit dem Server jeder Sprache erneut ab, wie unter
> [Jede Sprache mit einem Transkript abgleichen](#check-every-language-against-one-transcript).

## Entscheiden, wann ein Fallback erfolgen soll

Die [stdio-Regeln zur Abwärtskompatibilität](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
besagen, dass ein Client, der beide Versionen unterstützt, **SOLLTE** mit `server/discover`
testen, bevor er eine andere Anfrage sendet. Das Ergebnis bestimmt die Version:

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
Server antworten auf eine unbekannte Anfrage vor`initialize` mit „implementierungsdefinierten
Fehlern“, (häufig `-32601` oder `-32602`) gar nicht“
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-Ergebnisse

| Ergebnis der Probe | Vorgabe der Spezifikation | Dieses Labs `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Wähle eine Version aus `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` mit einer gemeinsam unterstützten Version | Modern. Verwende eine aufgeführte Version; kein Fallback. | Versucht es einmal mit dieser Version erneut | Versucht es einmal erneut | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, keine gemeinsam unterstützte Version | Modern. Kein Fallback. | `NoMutualVersionError` | Löst einen Fehler aus, wenn `supported` nur moderne Versionen aufführt; andernfalls erfolgt ein Fallback | `test_no_mutual_version_never_falls_back` |
| `-32020` oder `-32021` | Erkannte moderne Fehler weisen auf einen modernen Server hin | `ModernPeerError` | Führt einen Fallback durch | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ein anderer Fehler oder ein Ergebnis, das kein `DiscoverResult` | Legacy. Fallback ausführen. | Führt nur dann einen Fallback durch, wenn dies zulässig ist | Führt einen Fallback durch | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Keine Antwort innerhalb eines Timeouts | Legacy. Fallback ausführen. | Führt nur dann einen Fallback durch, wenn dies zulässig ist; der Timeout lässt sich vorgeben | Führt nach 10 Sekunden einen Fallback durch | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Berechtigungsfehler (`-32010`, ein implementierungsdefinierter Code, den dieses Lab verwendet) | Wörtlich genommen: „jeder andere Fehler“, also Legacy | `PermissionDeniedError`; führt niemals einen Fallback durch | Führt einen Fallback durch | `test_permission_error_on_the_probe_never_falls_back` |

Die SDK-Spalte stammt aus `negotiate_auto` in
`mcp/client/_probe.py` (L52-114). Das SDK wiederholt die Anfrage bei einer gemeinsam unterstützten `-32022` (L72-77)
und sendet bei jedem anderen JSON-RPC-Fehler `initialize` für jeden anderen JSON-RPC-Fehler (L80-81). Die Probe
hat einen Timeout von `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Die Zeile zu Berechtigungen ist die eine bewusste Abweichung des Labs vom Wortlaut der
Spezifikation. Die
[Versionsverwaltungsseite](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
besagt, dass alles außer einem erkannten modernen Fehler „einen Legacy-
Server kennzeichnet“. Das Lab wertet einen Berechtigungsfehler als Beleg für keine der beiden Versionen und
bricht ab. Ein Client kann das immer tun: Ein Client, der nur moderne Versionen unterstützt, schlägt hier ohnehin fehl, und eine
ohne Berechtigung gesendete Anfrage `initialize` behebt das
Berechtigungsproblem nicht.

### Streamable-HTTP-Ergebnisse

Bei HTTP **KANN** ein Client für beide Versionen zuerst eine moderne Anfrage versuchen. Bei
`400 Bad Request`sollte er **SOLLTE** den Antworttext prüfen: Ein erkannter moderner Fehler
bedeutet, dass die Anfrage erneut versucht oder korrigiert werden muss; bei einem leeren oder nicht erkannten Antworttext sollte
ein Fallback erfolgen
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Antwort | Dieses Lab | Test |
| --- | --- | --- |
| 400 mit leerem Antworttext | Möglicher Legacy-Server. Fallback nur, wenn zulässig. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 oder 403 | `PermissionDeniedError`, selbst wenn Legacy zulässig ist | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx oder ein Timeout | `PeerUnavailableError`. Ein Ausfall ist kein Beleg für eine bestimmte Version. | Durch den Richtliniencode abgedeckt; kein eingefrorener Peer |

Die HTTP-Regel bezieht sich auf `400` Antworttexte. Ein `401` oder `403` ist auf
[Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
zurückzuführen, nicht auf die Versionsverwaltung; deshalb wertet das Lab dies niemals als Versionshinweis. Die
Probenrichtlinie des TypeScript-SDKs trifft dieselbe Entscheidung. Die von SDK 2.3.0 `mode="auto"` tut das nicht: Über HTTP wird
ein einfaches 401 zu einem JSON-RPC-Fehler, und der Client stuft die Version herab.
`test_sdk_auto_mode_downgrades_on_a_bare_401` hält dieses Verhalten fest, damit du
siehst, warum das Lab es umschließt.

> [!IMPORTANT]
> Ein Fallback wegen eines fehlenden Tokens verschleiert das eigentliche Problem. Der Client
> verbindet sich mit 2025-11-25 und schlägt später fehl oder funktioniert mit weniger Funktionen, und
> niemand prüft die Zugangsdaten. Prüfe Berechtigungsfehler, bevor du die
> Version in Betracht ziehst.

## Eine unbemerkte Rückstufung zum Fehler machen

Die Kompatibilitätsmatrix der Spezifikation besagt, dass ein Client, der nur moderne Versionen unterstützt, bei einem Legacy-
Server fehlschlägt. Der Client **SOLLTE** zuerst eine Probe durchführen, damit der Fehler
vorhersehbar auftritt und „dem Benutzer einen umsetzbaren Fehler angezeigt wird“
([Versionsverwaltung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Das Lab erzwingt dies auf zwei Arten:

1. **Beim Verbindungsaufbau.** `negotiate(allow_legacy=False)` löst einen Fehler aus,
   `DowngradeRefusedError` wenn die Probe Legacy ergibt.
2. **Anhand des Traces.** `require_modern(records)` wird ein Fehler ausgelöst, `SilentDowngradeError`
   sofern das Wire keinen erfolgreichen `server/discover` und jede spätere
   Anfrage kein `2026-07-28` enthält, `_meta`Verwende dies als CI-Sicherung.

`test_client_requiring_modern_fails_loudly_on_old_peer` deckt beides ab.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` zeigt
warum die zweite Sicherung wichtig ist: `Client(mode="2026-07-28")` sendet keine Probe, daher
führt der alte Peer den Aufruf aus, `tools/call` bevor das SDK die Antwort zurückweist. Der Trace
zeigt, dass der Aufruf ausgeführt wurde, und `require_modern` kennzeichnet ihn.

## Nicht unterstützt bedeutet nicht fehlgeschlagen

Wenn ein Peer eine Funktion nicht ankündigt oder ein Tool nicht aufführt, enthält das Lab
meldet `unsupported` und sendet nichts. Ein `failed` Ergebnis bedeutet, dass die Anfrage
gesendet wurde und etwas schiefging: ein JSON-RPC-Fehler, `isError`, oder ein Ergebnis, das
das `outputSchema`des Tools verletzt. Die beiden Fälle erfordern unterschiedliche Lösungen. „Nicht unterstützt“
bedeutet, dass Sie einen anderen Weg wählen. „Fehlgeschlagen“ bedeutet, dass Sie die Ursache untersuchen.

Die [Tools-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
besagt, dass Server **MÜSSEN** strukturierte Ergebnisse zurückgeben, die dem Ausgabeschema entsprechen, und Clients
sollten **sie** validieren. SDK 2.3.0 validiert bei
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) und löst „Invalid structured content returned by tool“ aus (L1154). Das
Labor meldet dies als `failed`, in beiden Zeiträumen.

| Fall | Ergebnis | Test |
| --- | --- | --- |
| `structuredContent` entspricht `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` verletzt `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Legacy-Peer ohne die resources-Funktionalität | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Sprachunterschiede

Jedes SDK verwendet irgendwo weiterhin 2025-11-25 als Standard, sodass ein Upgrade allein Sie
auf der alten Revision belassen kann. Diese Tabelle zeigt, was geändert werden muss. Jede Karte enthält
die Details und Quellzeilen.

| Sprache | Vorher (im Stil von 2025-11-25) | Nachher (2026-07-28) | Downgrade-Falle | Quelle | Karte |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` mit `mode="auto"` oder `mode="2026-07-28"` | Über HTTP `mode="auto"` wird bei einem einfachen 401 heruntergestuft; bei einer festgelegten Version wird keine Probe gesendet | [Migration zu v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, Server und Core 2.4.0 sowie `@modelcontextprotocol/node` 2.1.2; `serveStdio()` oder `createMcpHandler()` mit `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Ein Standardwert `connect()` ist weiterhin der Handshake von 2025 | [Unterstützung für 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Zustandsbehaftetes HTTP; `ProtocolVersion` auf einer früheren Revision belassen | `ProtocolVersion = "2026-07-28"` bei Server- und Clientoptionen; `WithHttpTransport(o => o.Stateless = true)` | Ein Client ohne festgelegte Version wechselt nach einem 5-Sekunden- `DiscoverProbeTimeout`, den ein Kaltstart verpassen kann, auf eine frühere Version zurück | [v2.0.0-Version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` und `.client`, einschließlich des zustandslosen Legacy-Servers | `io.modelcontextprotocol.modern.server.McpServer` und `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Zustandsloses Legacy entspricht nicht 2026-07-28; Spring AI bleibt ohne die Einstellung beim Legacy-Verhalten | [v2.2.0-Version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` mit `ClientLifecycleMode::Discover` oder `Auto`; `with_legacy_session_mode(false)` | `serve()` wird weiterhin ausgeführt `initialize` | [rmcp-v3.0.0-Version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go und Ruby gehören nicht zu den Lernpfaden dieses Kurses. Die
[Referenznotizen zu Go und Ruby](cards/reference-go-ruby.md) behandeln Go 1.9.0s
`StreamableHTTPOptions.Stateless` und Rubys Subscription-Bus in Version 1.13.0.

> [!NOTE]
> Die Unterschiede in den Zeilen stammen aus den Versionshinweisen und Quelltexten der jeweiligen SDKs. Das
> gemeinsame Transkript unten wurde am 2026-12-04 in jeder Sprache ausgeführt. Auf jeder Karte
> steht, welche weiteren Snippets der Autor ausgeführt hat.

### Jede Sprache anhand eines Transkripts überprüfen

Der zustandslose Core-Server jeder Sprache gibt dasselbe Transkript mit neun Schritten wieder
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) mit
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Führen Sie jedes davon aus
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Sprache | Ordner | Build | Transkripttest | Hier ausführen |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ja: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` dann `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ja, mit einer stdio-Umgehungslösung (siehe unten) |
| C# | `dotnet` | `dotnet restore` dann `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ja: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ja: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ja: `Ran 1 test`, `OK` |

Die Befehle verwenden Windows-Pfade. Verwenden Sie unter macOS oder Linux Schrägstriche.
Die Beispiel-CI führt dasselbe Transkript für alle fünf Sprachen aus.

Das Transkript hat eine Abweichung des SDKs aufgedeckt. Im TypeScript-SDK 2.4.0 `serveStdio`
wird die Prüfung der Protokollversion nach der ersten modernen Anfrage eingestellt, sodass eine
nicht unterstützte Version den Server erreichte, anstatt `-32022`zurückzugeben. Die
TypeScript-Lösung fügt eine gekennzeichnete Prüfung für jede Anfrage hinzu. Die
[TypeScript-Karte](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
erläutert dies.

Die [Kompatibilitätsmatrix](capability-matrix.md) führt für jede Funktion und
Sprache den Test auf, der sie belegt, die erwartungsgemäß
nicht unterstützten Fälle und den Grund, warum eine Zelle UNVERIFIED ist.

Die optionale [datierte Remote-Beobachtung](remote-observations/README.md) zeigt,
warum dieser Unterschied wichtig ist: Am 5. Dezember verweigerte Microsoft Learn die moderne
Erkennung, während eine separat ausgewählte Legacy-Verbindung 2025-06-18 aushandelte.
Die Mitschnitte ändern nicht das Juli-Ziel des Kurses. Das reguläre Labor bleibt offline.

## Ebenen und Tools beantworten unterschiedliche Fragen

- **SDK-Ebenen.** In der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk),
  sind Rust und Ruby Tier 1 und Java Tier 2. Eine Ebene garantiert keine
  Unterstützung von Erweiterungen: Auf der Seite zu den [SDK-Ebenen](https://modelcontextprotocol.io/community/sdk-tiers)
  steht, dass Erweiterungen wie Tasks „für keine Ebene vorgeschrieben sind“.
- **Drei Prüfungen, drei Fragen.** Eine Paketwiederherstellung beantwortet die Frage: „Lassen sich die festgelegten
  Versionen auflösen?“ Ein erfolgreicher [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  beantwortet die Frage: „Hat dieser Server auf diesen einen Client geantwortet?“ Ein erfolgreicher
  [Upstream-Konformitäts-](https://github.com/modelcontextprotocol/conformance)
  testfall beantwortet die Frage: „Verhält sich der Server so, wie es dieses Szenario erwartet?“
  Conformance v0.1.16 wurde am 2026-03-27 veröffentlicht, vor der Revision vom 2026-07-28.
  Prüfen Sie daher, ob ein Szenario die von Ihnen anvisierte Revision abdeckt. Keine der
  drei Prüfungen verrät Ihnen, welche Revision bei einer bestimmten Verbindung verwendet wurde. Das zeigt der Trace.
  Das tut der Trace.

## Labor ausführen

Installieren Sie von [`solution/python`](solution/python/README.md)aus das festgelegte SDK
und testen Sie zunächst einen modernen Peer, dann einen Legacy-Peer:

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

Der zweite Befehl wird absichtlich mit dem Exitcode 1 beendet. Die
[Python-Lösung](solution/python/README.md) führt die anderen Peers auf: einen stummen
Peer, einen fehlerhaften und einen, der mit einem Berechtigungsfehler ablehnt.

## Überprüfen

Führen Sie von `solution/python`aus Folgendes aus:

```powershell
python -W error -m unittest -v test_migration
```

Erwarten Sie `Ran 25 tests` und `OK`. Die Testsuite benötigt kein Netzwerk, und Tests,
die auf einen stummen Peer warten, verwenden ein Timeout von 0,5 Sekunden statt zu schlafen. Außerdem
prüft sie Folgendes:

- Die gespeicherten Traces für vorher, nachher und den Fallback belegen 2025-11-25,
  2026-07-28 und einen absichtlichen Fallback; ein neuer Mitschnitt stimmt mit ihnen überein
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 weist eine `x-mcp-header` Annotation an einem `float` Parameter zurück, wenn
  Sie das Tool registrieren (`test_x_mcp_header_is_validated_at_registration`).
  Die [Tools-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  erlaubt die Annotation nur für Parameter vom Typ Integer, String und Boolean.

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
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, sowie
  `src/mcp/server/mcpserver/tools/base.py`. Die
  [Versionshinweise zu v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  beschreiben die Validierung bei der `x-mcp-header` Registrierung (#3620).
- Die TypeScript-, C-#-, Java-, Rust-, Go- und Ruby-Quellen sind auf jeder
  [Karte](#language-deltas).
- aufgeführt. Die eingefrorenen Peers in `solution/python` verwenden für ihre übertragenen Bytes ausschließlich die Standardbibliothek, sodass ein SDK-Upgrade nicht verändern kann, was sie senden.
  Die eingefrorenen Peers in

Zurück zum [Lernpfad des Moduls](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->