# Rust-Migrationskarte

> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie diese Karte, um einen Rust-MCP-Peer von der Revision 2025-11-25 auf
2026-07-28 mit dem offiziellen SDK zu migrieren, `rmcp` 3.12.1. Sie behandelt, wie ein Client
eine Revision auswählt, die MRTR-fähigen Antworttypen und den Ort, an dem der Serverzustand
gespeichert wird. Es gibt keine Erweiterungsübungen.

Die Quelllinks verweisen auf den
[`rmcp-v3.12.1` Tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Die Pfade beziehen sich auf `crates/rmcp/src`.

## Einstiegspunkt auswählen

- **Client.** `ServiceExt::serve` verwendet weiterhin den alten `initialize`
  Handshake (`service/client.rs`, Zeile 746). Um mit 2026-07-28 zu kommunizieren, rufen Sie
  `ClientServiceExt::serve_with_lifecycle` (Zeile 768) mit einem
  `ClientLifecycleMode` (Zeilen 749–762)auf. In den
  [rmcp-v3.0.0-Versionshinweisen](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  heißt es, Clients können „diesen Lebenszyklus mit `serve_with_lifecycle` und
  `ClientLifecycleMode::Discover` oder `Auto`".
- **Server.** Geben Sie die unterstützten Versionen zurück mit
  `ServerHandler::supported_protocol_versions`. Wenn die Liste keine Version enthält,
  lehnt rmcp `initialize` mit einem Handshake ab, wenn `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, Zeilen 478–505). Über
  HTTP verwenden Sie `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (umbenannt von `with_stateful_mode` in
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Wie Discover und Auto eine Revision auswählen

Beide Modi senden zuerst `server/discover` über `discover_startup`
(`service/client.rs`, Zeilen 1070–1190):

- Der `_meta` der Anfrage bezeichnet jeden Eintrag von `preferred_versions` der Reihe nach.
  Die Version in `ClientConfig::with_protocol_version` wird hier nicht verwendet.
- Bei einem `DiscoverResult`wählt rmcp die erste bevorzugte Version aus, die der
  Server auflistet (`select_protocol_version`, Zeile 326). Wenn keine übereinstimmt,
  wird `NoCompatibleProtocolVersion` (Zeile 1126)zurückgegeben. Ein leeres
  `preferred_versions` gibt `NoPreferredProtocolVersion` (Zeile 1083).
- Bei `-32022`versucht rmcp es erneut mit der nächsten bevorzugten Version, die der Fehler
  `data.supported` auflistet, oder gibt `NoCompatibleProtocolVersion`
  (Zeile 1169).
- Ein Erfolg, der kein `DiscoverResult`ist, etwa `{}`, gibt
  `ExpectedInitResult` (Zeile 1143)zurück. Keiner der beiden Modi führt ein Fallback aus.
- Jeder andere korrelierte JSON-RPC-Fehler kennzeichnet den Peer als veraltet (Zeile 1187),
  außer `-32021` und `-32020`, die moderne Ablehnungen darstellen
  (`is_modern_rejection_code`, Zeile 973). Transportfehler werden zurückgegeben und nicht als
  veraltet behandelt.
- Bei Streamable HTTP wird eine 4xx-Antwort auf `server/discover` zu einem korrelierten
  JSON-RPC-Fehler. rmcp behält den Fehler des Servers bei oder erzeugt `-32600`
  bei einem leeren oder reinen Text-Body. 401 und 403 bleiben Transportfehler
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Zeilen 412–454).

Die Modi unterscheiden sich nur darin, was als Nächstes geschieht (`service/client.rs`,
Zeilen 886–964):

- **`Initialize`** sendet niemals `server/discover`. Es führt den `initialize`
  Handshake mit der `ClientConfig` Version aus.
- **`Discover { preferred_versions }`** gibt den Fehler eines veralteten Peers zurück:
  „Der Discover-Modus führt kein Fallback aus“ (Zeile 902). Es gibt kein integriertes Timeout,
  also wartet es bei einem nicht reagierenden Peer weiter.
- **`Auto { preferred_versions, legacy_version }`** führt `initialize` nach einer
  veralteten Antwort aus. Schlägt das fehl, gibt es `LegacyFallbackFailed` mit beiden
  Fehlern (Zeilen 924–937)zurück. Es führt auch ein Fallback aus, wenn der Peer nicht innerhalb von
  10 Sekunden (`DEFAULT_AUTO_DISCOVER_TIMEOUT`antwortet, Zeile 764), und ignoriert dann eine
  verspätete Discover-Antwort (Zeilen 939–951)zurück. Beim Fallback `initialize` wird
  `legacy_version` verwendet, wenn es `Some`ist, andernfalls die `ClientConfig` Version
  (Zeilen 926–928 und 941–943).

Die `ClientConfig` Version ist standardmäßig `ProtocolVersion::LATEST`, nämlich
2026-07-28 (`model.rs`, Zeilen 156–159 und 176). Diese Revision hat keinen
Handshake, daher sendet ein nicht festgelegter `Auto` Fallback `initialize` mit
`"protocolVersion": "2026-07-28"`. Legen Sie die Version fest mit
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, Zeile 201). Das Timeout von 10 Sekunden lässt sich nicht konfigurieren über
`serve_with_lifecycle` (Zeile 862).

### Gemessene Auswahl

Wir haben alle Modi mit den eingefrorenen Peers der Lektion und dem `lifecycle`
Beispiel in der
[zustandslosen Rust-Core-Lösung](../../17-stateless-core/solution/rust/README.md).
ausgeführt. In den ersten fünf Zeilen wird `legacy_peer.py --discover-error <reply>`verwendet. Für die HTTP-
Zeilen wird `http_peer.py --discover-status <status>`verwendet. Ein Datum gibt die Revision an, die
gemeldet wurde; alles andere ist der Start- `peer_info().protocol_version` fehler.
ergab mit und ohne festgelegte `Auto` dasselbe Ergebnis
`legacy_version`.

| Peer-Antwort | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Kein Ergebnis nach 20 s | 2025-11-25 nach 10 s |
| HTTP 400, leerer Body | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust-Server 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Das Festlegen wirkt sich auf die Übertragung aus, nicht auf diese Tabelle. Beim Fallback sendet ein nicht festgelegter `Auto`
Client `initialize` mit `"protocolVersion": "2026-07-28"`, und ein festgelegter `Auto`
sendet 2025-11-25.

Was das für Ihren Client bedeutet:

- `Auto` führt ein Downgrade bei jedem Fehler aus, der auf einen veralteten Peer hindeutet, einschließlich `-32602` und
  `-32000`, sowie bei einem langsamen Peer. Prüfen Sie nach dem Start
  `peer_info().protocol_version` und protokollieren oder verweigern Sie ein Downgrade.
- `Auto` führt bei HTTP 401 oder 403 kein Downgrade aus, sodass ein Authentifizierungs-Proxy es nicht
  zum alten Handshake zwingen kann.
- `Discover` führt niemals ein Downgrade aus, aber bei einem nicht reagierenden Peer läuft auch kein Timeout ab.
  Umschließen Sie `serve_with_lifecycle` mit `tokio::time::timeout`.
- Ein `Initialize` Client kann keinen Server erreichen, der ausschließlich 2026-07-28 unterstützt.

## Der bestehende Rust-HTTP-Client verwendet Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
in Lektion 06 ruft `serve_with_lifecycle` mit
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
über `StreamableHttpClientTransport` (Zeilen 20–27)auf. Er gibt die ausgewählte
Revision aus `peer_info()` (Zeilen 32 und 40). Sein
`with_protocol_version(V_2026_07_28)` Aufruf (Zeilen 14–18) wirkt sich nicht auf die Discover-Auswahl aus.
Da kein Fallback vorhanden ist, schlägt er bei allen veralteten Peers fehl. Bei

beendet er sich mit
`http_peer.py`bei einer leeren 400-Antwort, `-32600` bei `AuthRequired` 401 und
bei 403. Sein Smoke-Test prüft, dass die `InsufficientScope` Anfragen
sind, dann `server/discover`, `tools/list`, anschließend `tools/call`mit
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, pro Anfrage `_meta`und ohne
`Mcp-Session-Id`.

## MRTR-fähige Antworttypen

- **Der Server.** `ServerHandler::call_tool` gibt `CallToolResponse`zurück, nicht
  `CallToolResult` (`handler/server.rs`, Zeile 639). `get_prompt` und
  `read_resource` geben `GetPromptResponse` und `ReadResourceResponse`
  (Zeilen 511 und 553). `CallToolResponse` ist `Complete`, `InputRequired`, oder
  `Task` (`model/mrtr.rs`, Zeilen 105–113)zurück und `CallToolResult` wandelt mit
  `.into()` (Zeile 115)um. rmcp sendet `input_required` nur an Peers mit 2026-07-28
  (`handler/server.rs`, Zeilen 86–113).
- **Der Client.** `RunningService::call_tool` beantwortet `input_required` Runden
  über Ihren `ClientHandler`bis zu `DEFAULT_MRTR_MAX_ROUNDS` (10)und
  gibt ein abschließendes `CallToolResult` (`service/client.rs`zurück, Zeile 2417;
  `model/mrtr.rs`, Zeile 53). `Peer::call_tool` sendet eine Runde und behandelt eine
  MRTR- oder Task-Antwort als unerwartet (Zeile 1832). Verwenden Sie zum Prüfen der Rohantwort
  `call_tool_once` (Zeile 1583).

Der Server aus Lektion 17 gibt nur `Complete` Ergebnisse zurück. Er testet weder
`InputRequired` noch `Task`.

## Zustand außerhalb des Anforderungshandlers speichern

In den rmcp-v3.0.0-Versionshinweisen heißt es: „RMCP erstellt für jede
Anfrage einen neuen Handler, daher muss dauerhafter Zustand außerhalb des Handlers gespeichert werden.“ Die
`StreamableHttpServerConfig` Dokumentation ergänzt, dass Anfragen von 2026-07-28 „immer zustandslos
verarbeitet werden“, unabhängig von der Einstellung für alte Sitzungen
(`transport/streamable_http_server/tower.rs`, Zeilen 227–230).

Der Server aus Lektion 17 speichert seine Körbe in einem `Store` (und
`Arc<Mutex<HashMap>>`) klont es in jeden Handler in der Service-Factory
(`replica_app` in
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Jeder Handle ist an den Aufrufer gebunden, der ihn erstellt hat. Ein Client, der zwischen Replikaten wechselt, behält daher seinen Korb, und andere Aufrufer können ihn nicht verwenden.
Andere Aufrufer können ihn nicht verwenden.

## Tier und Erweiterungen

Rust ist auf der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk).
Die [SDK-Tier-Seite](https://modelcontextprotocol.io/community/sdk-tiers)
besagt, dass Tier-1-SDKs „alle nicht experimentellen Funktionen implementieren“ und dass
„Protokollerweiterungen (wie Tasks und MCP Apps) für kein
Tier erforderlich sind“. rmcp 3.12.1 enthält Typen für die `io.modelcontextprotocol/tasks`
Erweiterung, aber diese Lektion testet sie nicht. Behaupten Sie anhand dieser Karte nicht, dass Rust Erweiterungen
unterstützt.

## Übung mit einem alten Peer ausführen

Die [Rust-Übung mit altem Peer](../solution/rust/README.md) führt die
Tests mit alten und modernen Peers/der Lektion gegen die eingefrorenen Python-Peers aus. Führen Sie
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`aus und starten Sie
`cargo test --locked` und erwarten Sie 13 erfolgreiche Tests in vier Binärdateien.

Die Tests bestätigen die gemessene Auswahltabelle und zeigen außerdem:

- **`Discover`** gibt den Fehler des veralteten Peers zurück, nachdem nur
  `server/discover`gesendet wurde, sodass es niemals unbemerkt ein Downgrade durchführt.
- **`Auto`** sendet `initialize` und wählt 2025-11-25 für `-32601`,
  `-32602`, `-32000`, ein leeres HTTP 400 und 10 Sekunden Stille. Außerdem
  greift auf `-32010` aus der Sonde zurück. Gegenüber einem strikten modernen Peer
  endet das in `LegacyFallbackFailed` mit beiden Fehlern.
- Nachdem `Auto` zurückfällt, `initialize` hat kein Timeout, daher sollte der Start in
  `tokio::time::timeout` in beiden Modi.
- rmcp validiert nicht `structuredContent` gegen `outputSchema` auf dem
  Client, daher validiert der `try_tool` dies.

## Paritätsprüfung ausführen

Verwenden Sie Rust 1.100.1 und Python 3.13.17 mit `mcp==2.3.0`. Führen Sie von
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Erwartet wird:

- **Cargo:** `4 passed` (Unit-Tests) und `2 passed` (`tests/wire.rs`).
- **Protokolltest:** `Ran 5 tests` und `OK`.
- **Transkripttest:** `Ran 1 test` und `OK`. Der Test spielt alle neun Schritte
  des gemeinsamen Wire-Transkripts erneut ab.

Um eine Zeile der Auswahltabelle zu reproduzieren, führen Sie das `lifecycle` Beispiel mit einem
Modus (`initialize`, `discover`, `auto`, oder `auto-pinned`) und einem Peer aus:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Erwartet wird `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Bei
`discover`, erwarten Sie `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` und Exitcode 1. Die Laufzeiten variieren.

Starten Sie für einen HTTP-Peer `http_peer.py` in einem Terminal. Es gibt
`Serving http://127.0.0.1:<port>/mcp`aus. Übergeben Sie diese URL in einem zweiten Terminal:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Um den Smoke-Test des Clients aus Lektion 06 auszuführen, wechseln Sie in
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Erwartet wird `1 passed` von `tests/smoke.rs`.

Diese Prüfungen decken die Erkennung, den Envelope pro Anfrage und Versionsfehler ab,
Cache-Hinweise mit einer festen Werkzeugreihenfolge, ein über zwei Replikate hinweg an den Aufrufer gebundenes Handle
und die Auswahl des Lebenszyklus bei eingefrorenen Peers. Nicht abgedeckt sind
MRTR `input_required` Runden, `subscriptions/listen`, Ressourcen oder irgendeine
Erweiterung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->