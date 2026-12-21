# Einen Peer vom November in Python migrieren

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Prüfe eingefrorene alte und neue MCP-Peers, greife nur dann auf 2025-11-25 zurück, wenn du
es erlaubst, und weise anhand der übertragenen Daten nach, welche Revision verwendet wurde. Lies zuerst die
[Lektionsübersicht](../../README.md) durch.

## Voraussetzungen und Einrichtung

Verwende Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/Linux aktivierst du mit `source .venv/bin/activate` stattdessen. Die einzige
Fixierung ist MCP SDK 2.3.0. Die Tests verwenden außerdem `jsonschema`, das bereits eine
Abhängigkeit ist. Um sie mit pytest auszuführen, installiere auch `"pytest>=9.2.0,<10"` .

## Inhalt dieses Ordners

| Datei | Rolle |
| --- | --- |
| `modern_peer.py` | Der migrierte Server. `MCPServer` aus SDK 2.3.0 stellt 2026-07-28 bereit und akzeptiert weiterhin einen `initialize` Handshake. |
| `legacy_peer.py` | Ein eingefrorener 2025-11-25-Server. `--discover-error` bestimmt, wie er antwortet `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, oder `silent`. |
| `broken_peer.py` | Ein Peer, der niemals antwortet (`--mode silent`) oder ungültiges JSON schreibt (`--mode garbage`). |
| `auth_error_peer.py` | Ein strenger 2026-07-28-Peer, der Aufrufe mit -32010 ablehnt, sofern `WEATHER_TOKEN=let-me-in` nicht gesetzt ist. `--guard-discover` lehnt auch die Abfrage ab. |
| `http_peer.py` | Ein lokaler Streamable-HTTP-Peer, der auf die Abfrage mit 401, 403 oder einem leeren 400 antwortet. Nur für Tests. |
| `frozen_wire.py` | JSON-RPC-Hilfsfunktionen aus der Standardbibliothek für die eingefrorenen Peers. Sie importieren das SDK nicht, sodass ein Upgrade ihre übertragenen Daten nicht ändern kann. |
| `probe_client.py` | Der Client: ein aufzeichnender Transport, die Fallback-Richtlinie und `prove_revision`. |
| `observe_learn.py` | Optionale, explizite `--live` Beobachtung des öffentlichen Learn-Endpunkts: Discovery oder eine unabhängig ausgewählte Auflistung des Legacy-Katalogs, niemals ein Tool-Aufruf. |
| `traces/*.jsonl` | Gespeicherte Traces davor, danach und mit Fallback. |
| `test_migration.py` | 25 Offline-Tests, einschließlich der Interpretation datierter Remote-Nachweise. |

## Ausführen

Probiere jeden Peer aus. Das standardmäßige Abfrage-Timeout beträgt 10 Sekunden, da ein kalter
`MCPServer` ein paar Sekunden zum Starten brauchen kann.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Erwartete Ausgabe, der Reihe nach:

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

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Der zweite und vierte Befehl werden mit Code 1 beendet. Füge `--trace my-run.jsonl` zu
einem beliebigen Befehl hinzu, damit sein JSON-Lines-Trace erhalten bleibt.

Um die gespeicherten Traces neu zu erstellen, führe `python -W error probe_client.py --record-traces`.
Die Ausgabe ist bytegenau stabil, daher bleibt `git diff traces` leer, solange nicht das SDK oder ein
Peer ändert, was über die Leitung übertragen wird.

Die optionale [Remote-Beobachtung](../../remote-observations/README.md) stellt
die eingefrorenen Peers einem datierten öffentlichen Endpunkt gegenüber. Für die Netzwerkbefehle ist
`--live`erforderlich; keiner der folgenden Tests kontaktiert diesen Dienst.

## Überprüfen

```powershell
python -W error -m unittest -v test_migration
```

Oder, wenn pytest installiert ist, `python -m pytest -q`. Erwarte
`Ran 25 tests` und `OK`. Die
Testsuite dauert etwa 20–60 Sekunden, hauptsächlich wegen des Starts der Peer-Prozesse. Jeder Peer
wird lokal ausgeführt und benötigt daher kein Netzwerk. Tests, die auf einen stummen Peer warten, verwenden ein
Timeout von 0,5 Sekunden, das der Test vorgibt; es gibt keine Wartepausen.

| Test | Was damit nachgewiesen wird |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Ein `DiscoverResult` wählt 2026-07-28 aus; die einzige Anfrage vor der Verwendung von Tools ist `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Ein erkanntes `-32022` mit `data.supported` wird einmal erneut mit einer gemeinsamen Version versucht und sendet niemals `initialize`. Der Test läuft mit dem SDK-Peer und dem strengen Peer. |
| `test_no_mutual_version_never_falls_back` | (b) Ein `-32022` ohne gemeinsame Version löst `NoMutualVersionError`aus, keinen Fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` und `-32021` weisen nach, dass der Peer modern ist; sie lösen daher niemals einen Fallback aus. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 und ein Ergebnis, das keine Discovery ermöglicht, führen alle zu einem Fallback; der Fallback ist also nicht an einen einzelnen Fehlercode gebunden. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Wenn innerhalb des vorgegebenen Timeouts keine Antwort eintrifft, wird bei entsprechender Erlaubnis ein Fallback ausgeführt, andernfalls wird er verweigert. |
| `test_dead_peer_fails_within_the_bound` | Ein Peer, der weder auf die Abfrage noch auf `initialize` antwortet, schlägt innerhalb des Zeitlimits fehl, und der Trace bleibt unbestätigt. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Ein stilles Downgrade schlägt fehl: Ein Client, der 2026-07-28 voraussetzt, löst `DowngradeRefusedError`aus, und `require_modern` löst `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` sendet keine Abfrage. Der alte Peer läuft `tools/call`, das SDK weist anschließend die Antwort zurück, und die Trace-Sicherung erkennt das. |
| `test_permission_error_on_the_probe_never_falls_back` | Ein -32010-Berechtigungsfehler bei der Abfrage löst niemals `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | aus. Ein abgelehnter Aufruf ist in der modernen Ära ein Fehler und kein Grund für ein Downgrade. Mit dem Token ist derselbe Aufruf erfolgreich. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 und 403 bei der Abfrage lösen `PermissionDeniedError` aus, selbst wenn Legacy erlaubt ist. |
| `test_http_empty_400_falls_back_only_when_allowed` | Ein leeres HTTP 400 gilt als Legacy-Nachweis und führt daher nur dann zu einem Fallback, wenn dieser erlaubt ist. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Erläutert, warum die Richtlinie des Labs strenger ist: SDK 2.3.0 `mode="auto"` führt bei einem bloßen 401 ein Downgrade durch. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validiert anhand der angekündigten `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativfall. Inhalte, die das Schema verletzen, werden in beiden Ären zurückgewiesen. |
| `test_unsupported_feature_is_reported_not_failed` | Eine fehlende Funktion oder ein fehlendes Tool wird als `unsupported` gemeldet, und es wird nichts gesendet. |
| `test_committed_traces_prove_old_and_new` | Die gespeicherten Traces belegen 2025-11-25 (vorher), 2026-07-28 (nachher)sowie einen absichtlichen Fallback. |
| `test_fresh_captures_match_the_committed_traces` | Eine neue Aufzeichnung stimmt mit dem gespeicherten Trace überein; eine unbemerkte Änderung der übertragenen Daten lässt CI daher fehlschlagen. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` bei einem `float` Parameter löst `InvalidSignature` aus, wenn du das Tool registrierst. |
| `test_observer_refuses_legacy_without_sending_initialize` | Eine fehlgeschlagene moderne Beobachtung startet niemals stillschweigend einen Legacy-Handshake. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Ein separater Legacy-Opt-in zeichnet die ausgehandelte Revision auf und listet eine Katalogseite auf, ohne ein Tool auszuführen. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 und 403 bleiben Fehler und gelten nicht als erfolgreiche Kompatibilitätsbeobachtungen. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Wird `--live` weggelassen, schlägt der Vorgang fehl, bevor eine Netzwerkverbindung hergestellt oder eine Ausgabedatei angelegt wird. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Die datierten Learn-Aufzeichnungen können die Wire-Evidence-Prüfung für Juli nicht bestehen. |

Um den Ordner auf Kompilierbarkeit zu prüfen, führe `python -m compileall -q .`.

Zurück zur [Lektionsübersicht](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->