# Übung mit einem älteren Peer in Rust

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Cargo-Projekt führt die Übung der Lektion mit älterem und modernem Peer mithilfe des
offiziellen Rust-SDKs aus, `rmcp` 3.12.1. Die Tests starten die eingefrorenen Python-Peers in
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), verbinden sich mit jedem rmcp-Lebenszyklusmodus und protokollieren
jede JSON-RPC-Nachricht. Sie weisen nach, welche Revision ausgeführt wurde, schlagen bei einer unbemerkten
Herabstufung fehl und unterscheiden bei der Ausgabe zwischen einem nicht unterstützten und einem fehlgeschlagenen Feature.
Lies zuerst die [Lektion](../../README.md) und die
[Rust-Migrationskarte](../../cards/rust.md).

## Voraussetzungen

- Rust 1.100.1 (Edition 2024, `rust-version = "1.100"`). Das Crate pinnt
  `rmcp = "=3.12.1"`, und `Cargo.lock` ist eingecheckt, also übergib immer
  `--locked`.
- Python 3.13 auf `PATH` als `python`. Die Peers verwenden nur die Standardbibliothek,
  es muss also nichts installiert werden. Um einen anderen Interpreter zu verwenden, setze die Umgebungsvariable `PYTHON`
  auf dessen Pfad.

Die HTTP-Tests verwenden rmcp's reqwest-Transport ohne TLS, daher benötigt der Build
keinen C-Compiler. Folge für die Windows-GNU-Toolchain den
[Hinweisen zur Windows-GNU-Toolchain](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
aus Lektion 17.

## Tests ausführen

Führe im aktuellen Ordner Folgendes aus:

```powershell
cargo test --locked
```

Es sollten vier Ergebniszeilen erscheinen, eine für jede Test-Binärdatei:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` dauert etwa 13 Sekunden, weil `Auto` 10 Sekunden
auf einen stummen Peer wartet, bevor es zurückfällt. Jeder Start läuft unter einer Zeitbegrenzung,
sodass ein fehlerhafter Peer einen Test fehlschlagen lässt, statt ihn aufzuhängen.

## Was das Projekt enthält

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) enthält die Hilfsfunktionen. Sie entsprechen
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` umschließt jeden rmcp-Clienttransport und schreibt jede Nachricht in eine
    `Trace`, in derselben `{"dir", "message"}`-Form wie die Python-Traces.
  - `connect` ruft `serve_with_lifecycle` innerhalb von `tokio::time::timeout` auf.
  - `refuse_downgrade` schlägt fehl, sofern rmcp nicht 2026-07-28 ausgewählt hat.
  - `prove_revision` und `require_modern` ermitteln allein anhand des Traces, welche
    Revision ausgeführt wurde.
  - `try_tool` und `try_resources` geben `ok`, `unsupported` oder `failed` zurück.
  - `check_output` prüft `structuredContent` anhand des
    `outputSchema` des Tools. Es deckt `type`, `properties`, `required` und `items` ab,
    was für das Tool dieser Lektion ausreicht. Verwende in der Produktion einen vollständigen JSON-Schema-Validator.

- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) behandelt, wie `Discover` und `Auto`
  eine Revision auswählen.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) behandelt Streamable-HTTP-Antworten.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) behandelt nicht unterstützte und fehlgeschlagene
  Ergebnisse sowie das Ausgabeschema.

Die Peers sind:

| Peer | Verhalten |
| --- | --- |
| `auth_error_peer.py` mit `WEATHER_TOKEN=let-me-in` | Strikter Server für 2026-07-28. Er verweigert `initialize` mit `-32022`. Ohne das Token gibt `get_forecast` `-32010` zurück. |
| `legacy_peer.py --discover-error <reply>` | Eingefrorener Server für 2025-11-25 mit nur der Fähigkeit `tools`. `<reply>` bestimmt, wie er auf `server/discover` antwortet. |
| `broken_peer.py --mode silent` | Liest Anfragen und antwortet nie. |
| `http_peer.py --discover-status <status>` | Eingefrorener Streamable-HTTP-Server für 2025-11-25, der auf `server/discover` mit `<status>` antwortet. |

## Was jeder Test nachweist

| Test | Was er nachweist | Spezifikationsregel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` wählt 2026-07-28 aus. Auf der Leitung stehen `server/discover`, `tools/list`, `tools/call`, ohne `initialize`. `get_forecast` gibt `structuredContent` zurück, das zu seinem `outputSchema` passt, und `require_modern` akzeptiert den Trace. | Ein Client für beide Ären „**SOLLTE** mit `server/discover` prüfen, bevor er eine andere Anfrage sendet“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Bei `-32601`, `-32602` und `-32000` gibt `Discover` den Fehler des Peers zurück, nachdem nur `server/discover` gesendet wurde. `Auto` sendet `initialize` mit 2025-11-25 und wählt 2025-11-25 aus, und `refuse_downgrade` erkennt das. Ein Ergebnis `{}` beendet beide Modi mit `ExpectedInitResult`. Beim modernen Peer wählt auch `Auto` 2026-07-28 aus. | „Der Rückfall **DARF NICHT** an einen einzelnen bestimmten Fehlercode gebunden sein“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Ein nur für moderne Server ausgelegter Client schlägt bei einem Legacy-Server fehl: „Bei stdio **SOLLTEN** Clients zuerst `server/discover` senden, um deterministisch fehlzuschlagen; der Client zeigt dem Benutzer dann einen umsetzbaren Fehler an“ ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Ohne `legacy_version` fragt der Rückfall von `initialize` die Version 2026-07-28 an, also die `ClientConfig`. Der Legacy-Peer antwortet weiterhin mit 2025-11-25. | SDK-Verhalten. Siehe [die Karte](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Die Trace-Prüfung weist einen Trace für 2025-11-25 zurück, obwohl der Tool-Aufruf funktioniert hat. Ein fehlgeschlagenes `Discover` hinterlässt einen nicht nachgewiesenen Trace, den die Prüfung ebenfalls zurückweist. | Dieselbe Versionsregel: einen umsetzbaren Fehler anzeigen und nicht unbemerkt weiterlaufen. |
| `silent_peers_are_bounded` | `Auto` fällt nach 10 Sekunden Stille zurück. `Discover` kehrt nie von selbst zurück, daher beendet die Zeitbegrenzung des Aufrufers (hier 3 Sekunden) es. Nach dem Rückfall von `Auto` wartet es auf `initialize` ohne eigene Zeitbegrenzung, daher wird ein nicht reagierender Peer nur durch die Zeitbegrenzung des Aufrufers (hier 13 Sekunden) beendet. | Ein Peer, der „innerhalb einer angemessenen Zeitüberschreitung nicht antwortet“, gilt als Legacy ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Ein 401 oder 403 bei `server/discover` beendet beide Modi mit der `WWW-Authenticate`-Challenge von `auth_challenge()`. Keiner sendet `initialize`. | 401 und 403 stammen aus der [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nicht aus der Versionsverwaltung, und sind daher kein Nachweis für eine Ära (Richtlinie der Lektion). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp wandelt einen leeren 400-Fehler in `-32600` um. `Discover` gibt diesen zurück; `Auto` fällt auf 2025-11-25 zurück. | Ein Client für beide Ären „**DARF** erkennen, welche Ära der Server implementiert, indem er zuerst eine moderne Anfrage versucht. Bei `400 Bad Request` **SOLLTE** der Client den Antworttext prüfen, bevor er zurückfällt“ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Dem Legacy-Peer fehlen die Fähigkeit `resources` und das Tool `get_alerts`. Beide sind `unsupported`, und auf der Leitung gibt es kein `resources/list` und nur ein `tools/call`, für `get_forecast`. | Beide Parteien **MÜSSEN** „nur Fähigkeiten verwenden, die erfolgreich ausgehandelt wurden“ ([Lebenszyklus 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Ohne das Token gibt `get_forecast` `-32010` zurück. Das Ergebnis ist `failed`, der Client bleibt bei 2026-07-28, und in beiden Modi wird nichts `initialize` gesendet. | Nur die Probe bestimmt die Ära. Ein fehlgeschlagener Aufruf ist ein Fehler, der untersucht werden muss (Richtlinie der Lektion). |
| `a_guarded_discover_fails_both_modes` | Wenn der Peer `server/discover` mit `-32010` verweigert, gibt `Discover` `-32010` zurück. `Auto` behandelt ihn als Legacy, sendet `initialize` und gibt `LegacyFallbackFailed` mit `-32010` und dem `-32022` des strikten Peers zurück. | Alles außer einem erkannten modernen Fehler „kennzeichnet einen Legacy-Server“ ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Die Richtlinie der Lektion führt bei einem Berechtigungsfehler nicht zum Rückfall; verwende dafür in Rust `Discover`. |
| `output_that_breaks_the_schema_is_a_failure` | Mit `--bad-output` gibt rmcp's `call_tool` das fehlerhafte `structuredContent` als Erfolg zurück. `try_tool` meldet `failed` in beiden Ären. | „Server **MÜSSEN** strukturierte Ergebnisse bereitstellen, die diesem Schema entsprechen. Clients **SOLLTEN** strukturierte Ergebnisse anhand dieses Schemas validieren“ ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Die zwei Unit-Tests in `src/lib.rs` prüfen `check_output` und dass
`prove_revision` eine Anfrage ohne die Version 2026-07-28 in `_meta` erkennt.

## Was rmcp tut und nicht tut

Wir haben dieses Verhalten in rmcp 3.12.1 beobachtet. Die Quellcodezeilen stehen in der
[Rust-Migrationskarte](../../cards/rust.md).

- `Discover` fällt nie zurück. Es gibt den Fehler des Peers zurück und hat keine
  eigene Zeitüberschreitung.
- `Auto` fällt bei jedem JSON-RPC-Fehler der Probe zurück, außer bei den modernen
  Fehlern `-32022`, `-32021` und `-32020`. Die Tests zeigen das für `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP) und `-32010`. Außerdem fällt es nach
  10 Sekunden Stille zurück. Diese Zeitüberschreitung ist nicht konfigurierbar.
- Nach dem Rückfall von `Auto` hat die Anfrage `initialize` keine Zeitüberschreitung. Umhülle
  den Start in beiden Modi mit `tokio::time::timeout`.
- Ein Erfolg, der kein `DiscoverResult` ist, etwa `{}`, beendet beide Modi
  mit `ExpectedInitResult`. Die stdio-Tabelle der Lektion stuft diese Antwort als
  Legacy ein, daher fällt `Auto` nicht zurück, obwohl die Lektion sagt, dass es das darf.
- Über HTTP bleibt ein 401- oder 403-Fehler ein Transportfehler, daher stuft `Auto` nicht
  zurück. `auth_challenge()` gibt für beide den Wert `WWW-Authenticate` zurück,
  aber `is_authorization_required()` ist nur bei 401 `true`.
- rmcp prüft auf dem Client nicht `structuredContent` anhand von `outputSchema`.
  Validiere es selbst, so wie `try_tool`.

## NICHT VERIFIZIERT

- **Andere Plattformen.** Wir haben die Tests nur unter Windows mit der
  `x86_64-pc-windows-gnu`-Toolchain ausgeführt. Linux-, macOS- und MSVC-Builds wurden nicht
  ausgeführt.
- **Formatierung und Lints.** `rustfmt` und `clippy` waren in der
  Validierungs-Toolchain nicht installiert, daher wurden `cargo fmt --check` und `cargo clippy` nicht
  ausgeführt.
- **Nicht abgedeckt.** Die Tests führen keinen `-32022`-Retry,
  `-32020` oder `-32021` bei der Probe, MRTR `input_required`-Runden oder die
  Tasks-Erweiterung aus. Kein eingefrorener Peer in dieser Lektion erzeugt solche Antworten.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->