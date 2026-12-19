# Alte-Peer-Übung in Rust

> Diese Lektion richtet sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Cargo-Projekt führt die Übung mit altem Peer und/modernem Peer mithilfe des
offiziellen Rust-SDKs, `rmcp` aus. Die Tests starten die eingefrorenen Python-Peers in
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), verbinden sich mit jedem rmcp-Lifecycle-Modus und protokollieren
jede JSON-RPC-Nachricht. Sie weisen nach, welche Revision ausgeführt wurde, schlagen bei einem stillen
Downgrade fehl und melden ein nicht unterstütztes Feature anders als einen fehlgeschlagenen Aufruf.
Lies zuerst die [Lektion](../../README.md) und die
[Rust-Migrationskarte](../../cards/rust.md) .

## Voraussetzungen

- Rust 1.100.1 (Edition 2024, `rust-version = "1.100"`). Das Crate pinnt
  `rmcp = "=3.12.1"`, und `Cargo.lock` ist eingecheckt, also immer
  `--locked`.
- Python 3.13 unter `PATH` als `python`. Die Peers verwenden nur die Standardbibliothek,
  daher muss nichts installiert werden. Um einen anderen Interpreter zu verwenden, setze die `PYTHON`
  Umgebungsvariable auf dessen Pfad.

Die HTTP-Tests verwenden den reqwest-Transport von rmcp ohne TLS, daher benötigt der Build
keinen C-Compiler. Für die Windows-GNU-Toolchain folge den
[Hinweisen zur Windows-GNU-Toolchain](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
aus Lektion 17.

## Tests ausführen

In diesem Ordner:

```powershell
cargo test --locked
```

Erwarte vier Ergebniszeilen, eine für jede Test-Binärdatei:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` dauert etwa 13 Sekunden, weil `Auto` 10 Sekunden wartet
auf einen stillen Peer, bevor ein Fallback erfolgt. Jeder Start wird zeitlich begrenzt,
sodass ein fehlerhafter Peer einen Test fehlschlagen lässt, statt ihn aufzuhängen.

## Inhalt des Projekts

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) enthält die Hilfsfunktionen. Sie spiegeln
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` umschließt jeden rmcp-Client-Transport und schreibt jede Nachricht in eine
    `Trace`, im selben `{"dir", "message"}` Format wie die Python-Traces.
  - `connect` ruft `serve_with_lifecycle` innerhalb von `tokio::time::timeout`.
  - `refuse_downgrade` schlägt fehl, sofern rmcp nicht 2026-07-28 ausgewählt hat.
  - `prove_revision` und `require_modern` entscheiden allein anhand des Traces, welche
    Revision ausgeführt wurde.
  - `try_tool` und `try_resources` geben `ok`, `unsupported`zurück, oder `failed`.
  - `check_output` prüft `structuredContent` anhand des
    `outputSchema`. Es deckt `type`, `properties`, `required`und `items`,
    ab, was für das Tool dieser Lektion genügt. Verwende in der Produktion einen vollständigen JSON-Schema-Validator
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) behandelt, wie `Discover` und `Auto`
  eine Revision auswählen.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) behandelt Streamable-HTTP-Antworten.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) behandelt nicht unterstützte und fehlgeschlagene
  Ergebnisse sowie das Ausgabeschema.

Die Peers sind:

| Peer | Verhalten |
| --- | --- |
| `auth_error_peer.py` mit `WEATHER_TOKEN=let-me-in` | Strikter Server für 2026-07-28. Er lehnt `initialize` mit `-32022`ab. Ohne Token `get_forecast` gibt `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Eingefrorener Server für 2025-11-25, der nur die `tools` Fähigkeit unterstützt. `<reply>` legt fest, wie er antwortet `server/discover`. |
| `broken_peer.py --mode silent` | Liest Anfragen und antwortet nie. |
| `http_peer.py --discover-status <status>` | Eingefrorener Streamable-HTTP-Server für 2025-11-25, der `server/discover` mit `<status>`. |

## Was jeder Test nachweist

| Test | Nachweis | Spezifikationsregel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` wählt 2026-07-28 aus. Auf dem Wire wird `server/discover`, `tools/list`, `tools/call`verwendet, ohne `initialize`. `get_forecast` gibt `structuredContent` zurück, das seiner `outputSchema`entspricht, und `require_modern` akzeptiert den Trace. | Ein Client für beide Epochen "**SOLLTE** mit `server/discover` testen, bevor er eine andere Anfrage sendet“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Gegen `-32601`, `-32602`und `-32000`, `Discover` gibt den Fehler des Peers zurück, nachdem nur `server/discover`. `Auto` sendet `initialize` bei 2025-11-25 und wählt 2025-11-25 aus, und `refuse_downgrade` fängt es ab. Ein `{}` Ergebnis beendet beide Modi mit `ExpectedInitResult`. Gegen den modernen Peer `Auto` wird ebenfalls 2026-07-28 ausgewählt. | „Der Fallback **DARF NICHT** an einen bestimmten Fehlercode gebunden sein“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Ein reiner moderner Client scheitert an einem alten Server: „Bei stdio müssen Clients **SOLLEN** zuerst `server/discover` senden, um deterministisch zu scheitern; der Client zeigt dem Benutzer dann einen umsetzbaren Fehler an“ ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Ohne `legacy_version`fragt der Fallback `initialize` nach 2026-07-28, der `ClientConfig` Version. Der alte Peer antwortet weiterhin mit 2025-11-25. | SDK-Verhalten. Siehe [die Karte](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Die Trace-Prüfung weist einen Trace für 2025-11-25 zurück, obwohl der Tool-Aufruf funktioniert hat. Ein fehlgeschlagener Aufruf `Discover` hinterlässt einen nicht belegten Trace, den die Prüfung ebenfalls zurückweist. | Dieselbe Versionierungsregel: einen umsetzbaren Fehler anzeigen, nicht stillschweigend fortfahren. |
| `silent_peers_are_bounded` | `Auto` wechselt nach 10 Sekunden ohne Antwort zum Fallback. `Discover` kehrt nie von selbst zurück, daher ((hier 3 Sekunden)) beendet ihn. Nach `Auto` dem Fallback wartet es auf `initialize` ohne eigene Zeitbegrenzung, sodass ein nicht reagierender Peer nur durch die Zeitbegrenzung des Aufrufers beendet wird ((hier 13 Sekunden)). | Ein Peer, der „nicht innerhalb eines angemessenen Zeitlimits antwortet“, ist ein alter Peer ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Ein 401 oder 403 bei `server/discover` beendet beide Modi mit der `WWW-Authenticate` Challenge von `auth_challenge()`. Keiner sendet `initialize`. | 401 und 403 stammen aus der [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nicht aus der Versionierung, und sind daher kein Hinweis auf die Epoche (Richtlinie der Lektion). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp wandelt ein leeres 400 in `-32600`. `Discover` um und gibt es zurück; `Auto` wechselt zum Fallback auf 2025-11-25. | Ein Client für beide Epochen "**DARF** erkennen, welche Epoche der Server implementiert, indem er zuerst eine moderne Anfrage versucht. Bei `400 Bad Request`sollte der Client **SOLLTE** den Antworttext prüfen, bevor er zum Fallback wechselt“ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Dem alten Peer fehlt die `resources` Fähigkeit und das `get_alerts` Tool. Beide sind `unsupported`, und auf dem Wire fehlen `resources/list` und es gibt nur einen `tools/call`, für `get_forecast`. | Beide Parteien **MÜSSEN** „Nur erfolgreich ausgehandelte Fähigkeiten verwenden“ ([Lifecycle von 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Ohne Token `get_forecast` gibt `-32010`zurück. Das Ergebnis ist `failed`, der Client bleibt bei 2026-07-28, und nichts sendet `initialize`, in beiden Modi. | Nur die Probe entscheidet über die Epoche. Ein fehlgeschlagener Aufruf ist kein Grund, die Untersuchung abzubrechen (Richtlinie der Lektion). |
| `a_guarded_discover_fails_both_modes` | Wenn der Peer `server/discover` mit `-32010`, `Discover` ablehnt, behandelt `-32010`. `Auto` es als alten Peer, sendet `initialize`und gibt `LegacyFallbackFailed` mit `-32010` und dem des strikten Peers `-32022`. | Alles außer einem erkannten modernen Fehler „weist auf einen alten Server hin“ ([Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Die Richtlinie der Lektion führt bei einem Berechtigungsfehler keinen Fallback aus; in Rust dafür `Discover` verwenden. |
| `output_that_breaks_the_schema_is_a_failure` | Mit `--bad-output`gibt rmcp `call_tool` den fehlerhaften `structuredContent` als Erfolg zurück. `try_tool` meldet `failed`, in beiden Epochen. | „Server **MÜSSEN** strukturierte Ergebnisse bereitstellen, die diesem Schema entsprechen. Clients **SOLLTEN** strukturierte Ergebnisse anhand dieses Schemas validieren“ ([Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Die beiden Unit-Tests in `src/lib.rs` prüfen `check_output` und dass
`prove_revision` eine Anfrage ohne die Version 2026-07-28 kennzeichnet `_meta` .

## Was rmcp tut und nicht tut

Diese Verhaltensweisen haben wir in rmcp 3.12.1 beobachtet. Die Quellcodezeilen stehen in der
[Rust-Migrationskarte](../../cards/rust.md).

- `Discover` führt nie einen Fallback aus. Es gibt den Fehler des Peers zurück und hat keine eigene
  Zeitüberschreitung.
- `Auto` führt bei jedem JSON-RPC-Fehler einen Fallback auf die Probe aus, außer bei den modernen
  Fehlern `-32022`, `-32021`und `-32020`. Die Tests zeigen dies für `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)und `-32010`. Außerdem erfolgt nach
  10 Sekunden ohne Antwort ein Fallback. Diese Zeitüberschreitung lässt sich nicht konfigurieren.
- Nachdem `Auto` zum Fallback gewechselt wurde, hat die `initialize` Anfrage keine Zeitüberschreitung. Umschließe
  den Start mit `tokio::time::timeout` in beiden Modi.
- Ein Erfolg, der kein `DiscoverResult`ist, etwa `{}`, beendet beide Modi
  mit `ExpectedInitResult`. Die stdio-Tabelle der Lektion stuft diese Antwort als
  alt ein, also `Auto` führt dort keinen Fallback aus, wo die Lektion ihn zulässt.
- Über HTTP bleibt ein 401 oder 403 ein Transportfehler, daher `Auto` führt keinen
  Downgrade aus. `auth_challenge()` gibt den `WWW-Authenticate` Wert für beide zurück,
  aber `is_authorization_required()` gilt `true` nur für 401.
- rmcp prüft `structuredContent` nicht anhand von `outputSchema` auf dem
  Client. Validiere es selbst, wie `try_tool` es tut.

## NICHT VERIFIZIERT

- **Andere Plattformen.** Wir haben die Tests nur unter Windows mit der
  `x86_64-pc-windows-gnu` Toolchain ausgeführt. Linux-, macOS- und MSVC-Builds wurden nicht
  ausgeführt.
- **Formatierung und Lints.** `rustfmt` und `clippy` waren in der
  Validierungstoolchain nicht installiert, daher wurden `cargo fmt --check` und `cargo clippy` nicht
  ausgeführt.
- **Nicht abgedeckt.** Die Tests behandeln keinen `-32022` Retry,
  `-32020` oder `-32021` beim Probeaufruf, keine MRTR- `input_required` Runden und nicht die
  Tasks-Erweiterung. Kein eingefrorener Peer in dieser Lektion erzeugt solche Antworten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->