# Rust-Migrationskarte

> Diese Lektion behandelt die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nutze diese Karte, um einen Rust-MCP-Peer mit dem offiziellen SDK von der Revision 2025-11-25 auf
2026-07-28 zu migrieren: `rmcp` 3.12.1. Sie erläutert, wie ein Client
eine Revision auswählt, welche MRTR-fähigen Antworttypen es gibt und wo der Serverzustand
gespeichert wird. Sie enthält keine Erweiterungsübungen.

Die Quelllinks verweisen auf das
[`rmcp-v3.12.1` Tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Pfade sind relativ zu `crates/rmcp/src`.

## Einstiegspunkt wählen

- **Client.** `ServiceExt::serve` führt weiterhin den alten `initialize`
  Handshake aus (`service/client.rs`, Zeile 746). Um 2026-07-28 zu verwenden, rufe
  `ClientServiceExt::serve_with_lifecycle` (Zeile 768) mit einem
  `ClientLifecycleMode` (Zeilen 749–762)auf. Die
  [Versionshinweise zu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  besagen, dass Clients „diesen Lebenszyklus aktivieren mit `serve_with_lifecycle` und
  `ClientLifecycleMode::Discover` oder `Auto`".
- **Server.** Gib die unterstützten Versionen aus
  `ServerHandler::supported_protocol_versions`zurück. Enthält die Liste keine Version
  mit Handshake, lehnt rmcp `initialize` mit `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, Zeilen 478–505)ab. Verwende
  über HTTP `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (umbenannt von `with_stateful_mode` in
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Wie Discover und Auto eine Revision auswählen

Beide Modi senden zuerst `server/discover` über `discover_startup`
(`service/client.rs`, Zeilen 1070–1190):

- Das `_meta` der Anfrage benennt nacheinander jeden Eintrag von `preferred_versions` .
  Die Version in `ClientConfig::with_protocol_version` wird hier nicht verwendet.
- Bei einem `DiscoverResult`wählt rmcp die erste bevorzugte Version, die der
  Server aufführt (`select_protocol_version`, Zeile 326). Passt keine davon,
  gibt es `NoCompatibleProtocolVersion` (Zeile 1126)zurück. Ein leeres
  `preferred_versions` führt zur Rückgabe von `NoPreferredProtocolVersion` (Zeile 1083).
- Bei `-32022`versucht es rmcp erneut mit der nächsten bevorzugten Version, die das
  `data.supported` des Fehlers aufführt, oder gibt `NoCompatibleProtocolVersion`
  (Zeile 1169).
- zurück. Eine erfolgreiche Antwort, die kein `DiscoverResult`ist, etwa `{}`, führt zur Rückgabe von
  `ExpectedInitResult` (Zeile 1143). Keiner der beiden Modi führt einen Fallback aus.
- Jeder andere zugeordnete JSON-RPC-Fehler kennzeichnet den Peer als veraltet (Zeile 1187),
  mit Ausnahme von `-32021` und `-32020`, die moderne Ablehnungen sind
  (`is_modern_rejection_code`, Zeile 973). Transportfehler werden zurückgegeben und nicht
  als Hinweis auf einen veralteten Peer behandelt.
- Über Streamable HTTP wird eine 4xx-Antwort auf `server/discover` zu einem zugeordneten
  JSON-RPC-Fehler. rmcp behält den ursprünglichen Serverfehler bei oder erzeugt `-32600`
  bei einem leeren oder reinen Text-Body. 401 und 403 bleiben Transportfehler
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Zeilen 412–454).

Die Modi unterscheiden sich nur darin, was danach geschieht (`service/client.rs`,
Zeilen 886–964):

- **`Initialize`** sendet niemals `server/discover`. Es führt den `initialize`
  Handshake mit der Version `ClientConfig` durch.
- **`Discover { preferred_versions }`** gibt den Fehler eines veralteten Peers zurück:
  „Der Discover-Modus führt keinen Fallback aus“ (Zeile 902). Er hat kein eingebautes Timeout
  und wartet daher weiter auf einen nicht antwortenden Peer.
- **`Auto { preferred_versions, legacy_version }`** führt `initialize` nach einer
  veralteten Antwort aus. Schlägt dies fehl, gibt es `LegacyFallbackFailed` mit beiden
  Fehlern zurück (Zeilen 924–937). Es führt auch einen Fallback aus, wenn der Peer nicht innerhalb von
  10 Sekunden antwortet (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, Zeile 764), und ignoriert dann eine
  verspätete Discover-Antwort (Zeilen 939–951). Das Fallback- `initialize` verwendet
  `legacy_version` falls es `Some`ist, andernfalls die `ClientConfig` Version
  (Zeilen 926–928 und 941–943).

Die Version von `ClientConfig` ist standardmäßig `ProtocolVersion::LATEST`, also
2026-07-28 (`model.rs`, Zeilen 156–159 und 176). Diese Revision hat keinen
Handshake, daher sendet ein nicht festgelegtes `Auto` beim Fallback `initialize` mit
`"protocolVersion": "2026-07-28"`. Lege sie fest mit
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, Zeile 201). Das Timeout von 10 Sekunden lässt sich nicht über
`serve_with_lifecycle` (Zeile 862).

### Gemessene Auswahl

Wir haben jeden Modus mit dem Beispiel `lifecycle`
aus der
[zustandslosen Rust-Kernlösung](../../17-stateless-core/solution/rust/README.md).
gegen die eingefrorenen Peers der Lektion ausgeführt. Die ersten fünf Zeilen verwenden `legacy_peer.py --discover-error <reply>`. Die HTTP-
Zeilen verwenden `http_peer.py --discover-status <status>`. Ein Datum ist die Revision,
die `peer_info().protocol_version` gemeldet hat; alles andere ist der
Startfehler. `Auto` lieferte mit und ohne festgelegtes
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
| Rust-17-Server | `-32022` | 2026-07-28 | 2026-07-28 |

Die Festlegung wirkt sich auf die Übertragung aus, nicht auf diese Tabelle. Beim Fallback sendet ein nicht festgelegtes `Auto`
den Wert `initialize` mit `"protocolVersion": "2026-07-28"`, und ein festgelegtes `Auto`
sendet 2025-11-25.

Was das für deinen Client bedeutet:

- `Auto` stuft bei jedem wie ein Legacy-Fehler wirkenden Fehler zurück, einschließlich `-32602` und
  `-32000`, sowie bei einem langsamen Peer. Prüfen Sie nach dem Start
  `peer_info().protocol_version` und protokollieren Sie ein Downgrade oder lehnen Sie es ab.
- `Auto` stuft bei HTTP 401 oder 403 nicht zurück, sodass ein Auth-Frontend es nicht dazu bringen kann
  zum Legacy-Handshake zurückzuwechseln.
- `Discover` stuft niemals zurück, läuft bei einem Peer, der nicht antwortet, aber auch nicht in einen Timeout.
  Umschließen Sie `serve_with_lifecycle` mit `tokio::time::timeout`.
- Ein `Initialize` Client kann keinen Server erreichen, der ausschließlich 2026-07-28 unterstützt.

## Der bestehende Rust-HTTP-Client verwendet Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
aus Lektion 06 ruft `serve_with_lifecycle` mit
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
über `StreamableHttpClientTransport` (Zeilen 20–27). Er gibt die ausgewählte
Revision aus `peer_info()` (den Zeilen 32 und 40). Sein
`with_protocol_version(V_2026_07_28)` Aufruf (in den Zeilen 14–18) beeinflusst die
Discover-Auswahl nicht.

Da es keinen Fallback gibt, schlägt er bei jedem Legacy-Peer fehl. Bei
`http_peer.py`wird er mit `-32600` bei einer leeren 400-Antwort beendet, `AuthRequired` bei
401 und `InsufficientScope` bei 403. Sein Smoke-Test prüft, dass die
Anfragen `server/discover`, `tools/list`sind, dann `tools/call`sind, mit
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, pro Anfrage `_meta`und ohne
`Mcp-Session-Id`.

## MRTR-fähige Antworttypen

- **Der Server.** `ServerHandler::call_tool` gibt `CallToolResponse`zurück, nicht
  `CallToolResult` (`handler/server.rs`in Zeile 639). `get_prompt` und
  `read_resource` geben `GetPromptResponse` sowie `ReadResourceResponse`
  (in den Zeilen 511 und 553). `CallToolResponse` ist `Complete`, `InputRequired`, oder
  `Task` (`model/mrtr.rs`in den Zeilen 105–113), und `CallToolResult` wandelt um mit
  `.into()` (Zeile 115). rmcp sendet `input_required` nur an Peers mit Version 2026-07-28
  (`handler/server.rs`in den Zeilen 86–113).
- **Der Client.** `RunningService::call_tool` beantwortet `input_required` Runden
  über Ihren `ClientHandler`, bis zu `DEFAULT_MRTR_MAX_ROUNDS` (10)und
  gibt eine abschließende `CallToolResult` (`service/client.rs`in Zeile 2417 zurück;
  `model/mrtr.rs`in Zeile 53). `Peer::call_tool` sendet eine Runde und behandelt eine
  MRTR- oder Task-Antwort als unerwartet (in Zeile 1832). Um die rohe Antwort zu untersuchen, verwenden Sie
  `call_tool_once` (Zeile 1583).

Der Server aus Lektion 17 gibt `Complete` nur Ergebnisse zurück. Er testet weder
`InputRequired` noch `Task`.

## Zustand außerhalb des Request-Handlers speichern

In den Versionshinweisen zu rmcp-v3.0.0 heißt es: „RMCP erstellt für jede
Anfrage einen neuen Handler, daher muss persistenter Zustand außerhalb des Handlers gespeichert werden.“ In den
`StreamableHttpServerConfig` Dokumentationshinweisen steht außerdem, dass Anfragen vom Typ 2026-07-28 „immer zustandslos
bearbeitet werden“, unabhängig von der Legacy-Session-Einstellung
(`transport/streamable_http_server/tower.rs`in den Zeilen 227–230).

Der Server aus Lektion 17 speichert seine Warenkörbe in einem `Store` (einem
`Arc<Mutex<HashMap>>`) und klont es in jeden Handler der Service-Factory
(`replica_app` in
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Jeder Handle ist an den Aufrufer gebunden, der ihn erstellt hat. So behält ein Client, der zwischen Replikaten wechselt,
seinen Warenkorb, und andere Aufrufer können ihn nicht verwenden.

## Tier und Erweiterungen

Rust ist Tier 1 auf der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk).
Die [SDK-Tier-Seite](https://modelcontextprotocol.io/community/sdk-tiers)
sagt, dass Tier-1-SDKs „alle nicht experimentellen Funktionen implementieren“ und dass
„Protokollerweiterungen (wie Tasks und MCP Apps) für kein
Tier erforderlich sind“. rmcp 3.12.1 enthält Typen für die `io.modelcontextprotocol/tasks`
Erweiterung, aber diese Lektion testet sie nicht. Behaupten Sie aufgrund dieser Karte nicht, Rust unterstütze Erweiterungen.
aus dieser Karte heraus.

## Den Test mit dem alten Peer ausführen

Der [Rust-Test mit altem Peer](../solution/rust/README.md) führt die Tests der Lektion für
alte Peers/und moderne Peers mit den eingefrorenen Python-Peers aus. Führen Sie von
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`aus
`cargo test --locked` aus und erwarten Sie 13 bestandene Tests in vier Binärdateien.

Die Tests bestätigen die gemessene Auswahltabelle und ergänzen Folgendes:

- **`Discover`** gibt den Fehler des Legacy-Peers zurück, nachdem es nur
  `server/discover`gesendet hat; es führt also niemals stillschweigend ein Downgrade durch.
- **`Auto`** sendet `initialize` und wählt für `-32601`,
  `-32602`, `-32000`, eine leere HTTP-400-Antwort und 10 Sekunden Stille die Version 2025-11-25 aus. Außerdem
  fällt zurück bei `-32010` aus der Probe. Bei einem strikten modernen Peer
  endet dies mit `LegacyFallbackFailed` beiden Fehlern.
- Nach dem `Auto` Zurückfallen `initialize` gibt es keinen Timeout; umschließen Sie den Start daher
  `tokio::time::timeout` in beiden Modi mit
- rmcp validiert nicht `structuredContent` gegen `outputSchema` auf dem
  Client; der Test dagegen `try_tool` schon.

## Den Paritätscheck ausführen

Verwenden Sie Rust 1.100.1 und Python 3.13.17 mit `mcp==2.3.0`. Führen Sie von
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

aus. Erwartet wird:

- **Cargo:** `4 passed` (Unit-Tests) und `2 passed` (`tests/wire.rs`).
- **Protokolltest:** `Ran 5 tests` und `OK`.
- **Transkript-Test:** `Ran 1 test` und `OK`. Der Test spielt alle neun Schritte des gemeinsamen Wire-Transkripts erneut ab.
  des gemeinsamen Wire-Transkripts erneut ab.

Um eine Zeile der Auswahltabelle nachzustellen, führen Sie das `lifecycle` Beispiel mit einem
Modus (`initialize`, `discover`, `auto`oder `auto-pinned`) und einem Peer aus:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Erwartet wird `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Mit
`discover`erwarten Sie `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` und Exit-Code 1. Die Laufzeiten variieren.

Um einen HTTP-Peer zu verwenden, starten Sie `http_peer.py` in einem Terminal. Es gibt
`Serving http://127.0.0.1:<port>/mcp`aus. Geben Sie in einem zweiten Terminal diese URL an:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Um den Smoke-Test des Clients aus Lektion 06 auszuführen, wechseln Sie zu
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Erwartet wird `1 passed` aus `tests/smoke.rs`.

Diese Prüfungen decken die Erkennung, den Request-Umschlag und Versionsfehler,
Cache-Hinweise mit einer festen Werkzeugreihenfolge, einen an den Aufrufer gebundenen Handle über zwei
Replikate hinweg sowie die Lifecycle-Auswahl anhand eingefrorener Peers ab. Nicht abgedeckt sind
MRTR- `input_required` Runden, `subscriptions/listen`, Ressourcen oder sonstige
Erweiterungen.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->