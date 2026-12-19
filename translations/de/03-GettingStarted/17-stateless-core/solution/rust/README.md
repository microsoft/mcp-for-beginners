# Zustandsloser Kern in Rust

> Diese Lektion richtet sich nach [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erlernen Sie Discovery, Metadaten pro Aufruf, explizite Handles und replikaübergreifende
Autorisierung mit dem offiziellen Rust-SDK (`rmcp`). Lesen Sie die
[Lektion und den Warnhinweis zur nur lokal gültigen Identität](../../README.md) bevor Sie den HTTP-
Modus ausführen. Dieser Port bietet dieselben Tools, dasselbe Wire-Verhalten und dieselben Tests wie die Python-,
TypeScript- und C# Lösungen.

## Voraussetzungen und Einrichtung

Verwenden Sie Rust 1.100.1 (Edition 2024, `rust-version = "1.100"`). Die Crate pinnt
`rmcp = "=3.12.1"`; `Cargo.lock` ist eingecheckt, übergeben Sie daher immer `--locked`. In
diesem Verzeichnis:

```powershell
cargo build --locked
```

Erstellen Sie vor dem Starten des Clients einen Build: Er startet die benachbarte `server` Binärdatei aus
demselben `target` Ordner. Python 3.13.17 mit `mcp==2.3.0` wird nur benötigt für
die gemeinsamen Protokolltests in [Überprüfen](#verify).

## Ausführen

```powershell
cargo run --locked --quiet --bin client
```

Erwartete Ausgabe:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Für HTTP lassen Sie diesen Server laufen. Er gibt aus
`{"url":"http://127.0.0.1:8017/mcp"}`; übergeben Sie `--port 0` für einen dynamisch zugewiesenen Port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

In einem anderen Terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Erwarten Sie dieselben Zeilen, außer dass `Created on A; continued on B` (die Reihenfolge
umgekehrt sein kann). Beenden Sie den Server mit Ctrl+C.

## Überprüfen

Führen Sie diese Befehle aus diesem Ordner aus, nachdem `cargo build --locked`. Unter macOS oder Linux
verwenden Sie `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Erwarten Sie `4 passed` (Unit-Tests) und `2 passed` (`tests/wire.rs`) aus Cargo, fünf
bestandene Protokolltests, einen bestandenen Transkripttest (neun Wire-Schritte)und zwei
aufgeführte Tools. Das `tools/call` Ergebnis enthält ein `basket_id` und
`"replica": "stdio"`.

Richten Sie die Python-Harnesses auf die erstellte Binärdatei aus, nicht auf `cargo run`. Jeder Harness
wartet 15 Sekunden pro Antwort, und ein langsamer `cargo run` Build zählt zu
dieser Wartezeit.

## Was rmcp hier leistet und was nicht

rmcp 3.12.1 bietet ohne zusätzlichen Code in diesem Beispiel:

- `server/discover` und Prüfungen pro Anfrage `_meta` gibt bei einer nicht unterstützten Version
  zurück `-32022`; bei fehlenden Metadaten gibt es zurück `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`Cache-Hinweisfelder und `Mcp-Method`/`Mcp-Name`
  Header-Validierung (`-32020`).
- Den Client-Lebenszyklus, Metadaten pro Anfrage, MRTR-Runden in
  `RunningService::call_tool`und die standardmäßigen HTTP-Header.
- Loopback- `Host` und `Origin` -Prüfungen; akzeptiert werden nur `localhost` und `127.0.0.1` Ursprünge
  mit HTTP.

Dieses Beispiel implementiert:

- **Reihenfolge der Tools.** `ToolRouter::list_all()` sortiert Tools nach Namen
  (`handler/server/router/tool.rs`), daher `list_tools` wird manuell geschrieben, damit
  `create_basket` vor `add_document`. Es setzt `ttlMs: 0` und
  `cacheScope: "private"`.
- **Die absichtliche `1900-01-01` Probe.** Über STDIO überschreibt der Client
  `_meta` für eine Anfrage mit `PeerRequestOptions::with_meta`. Über HTTP
  sendet er einen rohen POST: Der SDK-Transport fügt `Mcp-Method` nur für
  2026-07-28 oder später (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identität, Replikate und Gateway.** Die axum-Middleware erzwingt die
  Lehr-Token und akzeptiert nur Loopback-Origins. rmcp kopiert die HTTP-Anfrage
  `Parts` in den Anfragekontext, aus dem der Handler den Aufrufer ausliest.
  Die beiden Replikate und das Round-Robin-Gateway verwenden axum, nicht rmcp.
- **Handles.** Der Store, zufällige Handles mit 24 Byte, eine Ablaufzeit von fünf Minuten und das
  Limit von 100 Körben befinden sich in `Store`, gemeinsam genutzt über ein `Arc`.

Dieses Beispiel stellt keine Ressourcen bereit und prüft daher nicht, ob `resources/read`
für eine fehlende Ressource zurückgibt. `-32602` Es testet auch keine MRTR-
`input_required` Ergebnisse, `subscriptions/listen`oder die Tasks-Erweiterung. rmcp
hat Typen für all diese Dinge, aber diese Lektion überprüft sie nicht.

### Hinweise zur Windows-GNU-Toolchain

Wir haben mit `x86_64-pc-windows-gnu`validiert, da die MSVC-Toolchain
Visual Studio Build Tools erfordert. Mit der GNU-Toolchain:

- Die `windows-link` Abhängigkeit benötigt `dlltool`, wofür ein Assembler erforderlich ist
  (`as.exe`) , den die Rust-GNU-Toolchain nicht mitliefert. Das
  `dlltool` läuft `as` aus dem eigenen Ordner und nicht aus `PATH`, kopieren Sie daher MinGW-w64-
  Binutils `as.exe` (und die DLLs daneben) nach
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Ein erneuter Lauf
  bei dem `as.exe` allein auf `PATH` gesetzt war, schlug fehl mit `CreateProcess`.
- MinGW `dlltool` schlägt bei Pfaden fehl, die länger als 260 Zeichen sind. Falls der Build
  meldet `Can't open def file`, legen Sie ein kurzes `CARGO_TARGET_DIR`fest, zum Beispiel
  `C:\t`. Die Binärdateien liegen dann dort statt in `target\debug`.

Diese Schritte gelten nur für die Windows-GNU-Toolchain. Linux-, macOS- und MSVC-
Builds wurden für dieses Beispiel nicht ausgeführt.

## Migrationsunterschiede

Dies sind die Änderungen von einem rmcp-2.x-Server und -Client aus der Zeit um 2025-11-25 zu diesem
Beispiel für 2026-07-28. rmcp 3.0.0 war die erste Version mit Unterstützung für 2026-07-28.

- **Clientstart.** In rmcp 2.x `client_config.serve(transport)` führt
  `initialize`aus, dann `notifications/initialized`. Dieser Client ruft
  `serve_with_lifecycle` mit
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  auf. Er sendet `server/discover` und wählt die erste bevorzugte Version aus, die der
  Server auflistet.
- **Handshake.** Eine Sitzung vom 2025-11-25 wird einmal ausgehandelt. 2026-07-28 hat keinen
  Handshake. Dieser Server listet nur 2026-07-28 auf, daher weist rmcp einen Legacy-
  `initialize` mit `-32022`.
- **Anfragemetadaten.** In 2025-11-25 enthält die Sitzung die Version und
  Fähigkeiten. Jetzt enthält jede Anfrage `_meta` mit der Protokollversion,
  Client-Info und Client-Fähigkeiten. Der Server weist eine nicht unterstützte
  Version (`-32022`) oder fehlende Felder zurück (`-32602`).
- **HTTP.** Server von 2025-11-25 verwenden `Mcp-Session-Id`, einen GET-Stream und
  `with_stateful_mode`. Dieser Server sendet keinen Sitzung-Header. Er verwendet
  `with_legacy_session_mode(false)` (umbenannt von `with_stateful_mode`) und
  `with_stateless_protocol_metadata_required(true)`.
- **Serverzustand.** Handlerzustand galt früher für die Dauer einer Sitzung. Über HTTP
  erstellt rmcp jetzt für jede Anfrage einen neuen Handler, sodass der Korb-Store außerhalb
  davon lebt.
- **Tool-Ergebnisse.** `call_tool` gab früher `CallToolResult`zurück. Jetzt
  gibt das MRTR-fähige `CallToolResponse`; `.into()` wandelt ein
  `CallToolResult`.
- **Versionsrichtlinie.** Die Version war früher implizit. Jetzt
  `supported_protocol_versions()` und `get_info().with_protocol_version(...)`
  geben 2026-07-28 an. Der Client verwendet `Discover`, nicht `Auto`, sodass ein Legacy-Peer
  einen Fehler darstellt und kein stilles Downgrade.

Wie `Discover` und `Auto` ein Protokoll auswählen, erfahren Sie auf der
[Rust-Migrationskarte](../../../20-migrate-legacy-peer/cards/rust.md). Um
die Modi selbst zu vergleichen, führen Sie das `lifecycle` Beispiel mit einem Peer aus:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Erwarten Sie `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Die
Modi sind `initialize`, `discover`, `auto`, und `auto-pinned`. Für einen HTTP-
Peer übergeben Sie `http <url>` statt eines Befehls.

Quellen:

- [rmcp-v3.0.0-Versionshinweise](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  und die [RMCP-3.0-Migrationsanleitung](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1-Version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  und das zugehörige [Änderungsprotokoll](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Das Spezifikations- [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [Lebenszyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  und [Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->