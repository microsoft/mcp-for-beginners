# Bericht zur Produktionslücke: Implementierungsbericht

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Berichtsdatum:** 2026-12-05.
**Kurzbericht:** „MCP für Einsteiger: Wo der aktuelle Kurs vor der Produktion endet“,
geprüft `063e064` anhand der stabilen Revision 2026-07-28.
**Branch-Basis:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Umfang:** englischsprachige Quellen in den Modulen 00–12, Stammdokumente und CI. Keine Datei unter
`translations/` oder `translated_images/` wurde bearbeitet.

> [!NOTE]
> Dieser Bericht ersetzt die Aussagen zu offenen Lücken in
> [dem Migrationsinventar vom 2026-07-28](mcp-2026-07-28-migration.md) in denen die beiden
> voneinander abweichen. Dieses Inventar bleibt als datierte Prüfchronik unverändert.

## So sind die Ergebnisse zu lesen

**Das fehlende Client-/Server-Gate ist jetzt implementiert.** Abgleich mit dem Plan
ergab am 5. Dezember, dass das ursprüngliche Gate nur Server prüfte. Die Nachprüfung
ergänzt alle 32 erforderlichen Upstream-Client-Szenarien sowie einen negativen Client und hält
die Ergebnisse fest. Die 36 Matrixzeilen erfüllen die Kriterien für/Test-Fixtures
unten; dies ist keine Zertifizierung der Produktionsreife. Fünf kanonische
Serverfehler wurden behoben; **29 sind weiterhin ausdrücklich als nicht
im Umfang der Lektion implementiert**.

- **Getestet** bedeutet, dass ein eingecheckter Test das Verhalten ausübt und in der
  unten beschriebenen Umgebung bestanden wurde.
- **Vermittelt** bedeutet, dass eine Lektion die Regel erklärt, aber kein Kursbeispiel eine
  ausführbare Entsprechung dafür hat. Der Grund wird genannt.
- **NICHT VERIFIZIERT** bedeutet, dass eine Prüfung nicht ausgeführt wurde; der Grund wird angegeben.
- Ein OK-Status in der Lückenmatrix bedeutet, dass die im Kurzbericht empfohlene Maßnahme
  umgesetzt wurde und die zugehörige Fixture oder der Test bestanden wurde. Er zertifiziert nicht jede
  Implementierung im Kurs.

## Umgebung

| Werkzeug | Verwendete Version | Repository-Zielversion |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (auf dem Build-Rechner nicht verfügbar; für den exakten Patch NICHT VERIFIZIERT) |
| `mcp` (Python-SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET-SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream-Konformität | `@modelcontextprotocol/conformance@0.2.0-alpha.12` unter `c37eec8` | Siehe [Konformitäts-Pin](#open-decisions-and-defaults) |

Alle lokalen Läufe erfolgten unter Windows 11. Paketwiederherstellungen verwendeten einen internen Spiegelserver; daher ist eine Wiederherstellung von
öffentlichem npm oder PyPI NICHT VERIFIZIERT.

Die obige lokale Umgebung ist von den
[beobachteten GitHub-Actions-Läufen](#observed-github-actions)zu unterscheiden. Die
[datierten Remote-Beobachtungen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
verwendeten denselben Python-Client, ohne Zugangsdaten oder Toolaufrufe.

## Reproduktion von Abschnitt 10

| Befehl | Ergebnis |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 Tests OK, einschließlich Akzeptanz von localhost/127.0.0.1-Origin und Ablehnung eines externen Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 Tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 bestanden |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 bestanden |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 bestanden |

Alle fünf Befehle wurden am 5. Dezember nach den Änderungen an den Remote-Beobachtungen erneut ausgeführt.
Nach der Änderung für Loopback-Origin wurden die Protokolltests für 3.17 und beide Upstream-
Serverläufe erneut ausgeführt: Der Lektionsserver hat 29 bekannte, 0 unerwartete und 0 veraltete
Baseline-Prüfungen; die Referenz-Fixture besteht alle 37 erforderlichen Szenarien
ohne Baseline. Die erweiterte Migrationssuite bestand separat **25 Tests,
21 Untertests**; ihre fünf Beobachtungstests verwenden ausschließlich Loopback oder eingefrorene Frames.

Die HTTP-Bereitschaftsprüfung für 3.18 läuft bei einem kalten ersten Start nicht mehr in einen Timeout. Die Korrektur
befindet sich in [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
keine Assertion wurde abgeschwächt.

### Beispiel-CI- und Sprach-Suites

Der Beispiel-Runner ist [`samples_ci.py`](../../../.github/scripts/samples_ci.py), gesteuert
von [`samples.json`](../../../.github/samples.json). Seine eigenen Unit-Tests bestehen (55 OK,
einschließlich der Auswahl der Offline-Migrationssuite, wenn sich eine Remote-Aufzeichnung ändert).
Dies sind Ergebnisse einzelner Suites, keine kursweite Erfolgsquote.

| Ökosystem | Ergebnis | Nicht ausgeführt, Grund |
| --- | --- | --- |
| npm (TypeScript) | Bestanden | Keiner |
| pip (Python) | Bestanden | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NICHT VERIFIZIERT (benötigt den AI-Toolkit-Host). Der Suite-Befehl von Modul 05 besteht (33 bestanden), aber die CI-Installation ist NICHT VERIFIZIERT, weil der Spiegelserver hinterherhinkt `openai==3.61.0`, ein Upstream-Dependabot-Pin |
| NuGet (.NET) | Bestanden | Keiner |
| Maven (Java) | Bestanden | Keiner |
| Cargo (Rust) | Bestanden | `03-llm-client` und `06-http-streaming` der HTTP-Server benötigt einen C-Compiler für `ring`/`aws-lc-sys`; auf diesem Rechner NICHT VERIFIZIERT |
| Upstream-Konformität | Nachprüfungen vor Ort: 32 erforderliche Client-Szenarien bestanden (402 Prüfungen); 37 erforderliche Fixture-Server-Szenarien bestanden; beide negativen Kontrollen schlagen genau wie erwartet fehl; der kanonische Server hat 29 bekannte, 0 unerwartete und 0 veraltete Fehler | Frühere GitHub Actions unter `def2bac38` deckten nur Server und 34 kanonische Fehler ab; sie bestätigen nicht die Nachprüfung |

Ein einfaches `pytest` in `05-AdvancedTopics` sammelte zuvor rekursiv die Laborverzeichnisse ein,
wobei `client.py` und `server.py` Namen kollidieren.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) beschränkt es jetzt
auf die Modulsuite und entspricht damit dem CI-Befehl. Die Labs behalten ihre eigenen
`unittest` Befehle.

### Beobachtete GitHub Actions

Der [Konformitätslauf](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
wurde erfolgreich abgeschlossen am **2026-12-05 um 01:58:02 UTC** für
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Die Protokolle zeigen:

- Kanonischer Server: 34 als Baseline erfasste bekannte Fehler, 0 unerwartete, 0 veraltete.
- Fixture-Server: keine fehlgeschlagenen erforderlichen Prüfungen.
- Negative Fixture: Exitcode 1 genau bei den drei erwarteten Versionsprüfungen.

Der [Beispiel-CI-Lauf](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
für dieselbe Revision wurde erfolgreich abgeschlossen am **2026-12-05 um 02:08:12 UTC**:
alle **58 Jobs** waren erfolgreich (Auswahl plus 57 Beispiel-Jobs). Dazu gehören die
TypeScript-Authentifizierungstests, Wire-Treiber, Python-/.NET-Verträge und Java-/Rust-Suites.
Der Workflow lief auf `ubuntu-24.04`; die fünf Sprach-Jobs für Lektion 3.20, einschließlich
der neuen Offline-Tests für Remote-Beobachtungen, waren erfolgreich. Dies sind Ergebnisse von Workflow-Jobs,
keine kursweite Erfolgsquote einzelner Testfälle.

Diese Läufe ersetzen die früheren Nachweise unter `da9ffd081`, einschließlich des im Bericht genannten
früheren Vorbehalts zur noch ausstehenden Linux-Verifizierung. Sie bestätigen nur die angegebene Revision;
weder ein Job in der Warteschlange noch der Erfolg einer früheren Revision bestätigt einen neueren Commit.

### Nachprüfung der Konformität, 5. Dezember

Das neue [Client-Gate](../.github/conformance/README.md#sdk-client-and-negative-client)
hat keine Fehler-Baseline. Alle 32 erforderlichen Szenarien bestehen, einschließlich der
negativen Issuer-Fälle, der Scope-Erweiterung, Metadaten, Header-Spiegelung und MRTR.
Sieben zusätzliche informative Szenarien werden von diesem Treiber ausdrücklich nicht unterstützt; ihre Upstream-Fehler
werden separat festgehalten.

Der Client mit fehlenden Metadaten schlägt nur
`request-metadata:sep-2575-client-populates-meta`fehl. Sieben Runner-Tests decken
fehlende Ergebnisse, unerwartete Erfolge und falsche Fehler ab. Zwei Tests mit echtem Gateway
decken den behobenen Subscription-Stream und Identitätsmetadaten ab. Alle fünf Befehle aus §10
behalten nach den Änderungen ihre aufgezeichneten Erfolgszahlen bei.

Die kanonische Baseline sank von 34 auf 29, nachdem gepufferte Listen-
Antworten repariert, Versionsmetadaten für Replikate ergänzt und ausschließlich Loopback-Origins
in den HTTP-Sprachimplementierungen für 3.17 zugelassen wurden.
Jeder verbleibende Eintrag ist als `not implemented in lesson scope`gekennzeichnet; das
Beispiel mit zwei Tools legt diese Upstream-Fixture-Funktionen nicht offen.
Separat dazu besteht die vollständige Referenz-Fixture alle 37 erforderlichen Server-Szenarien
ohne Baseline. Dieses Fixture-Ergebnis zertifiziert nicht das Lektionsbeispiel.

Der gepinnte `json-schema-ref-no-deref` Client-Mock erfordert ausdrücklich einen
ausgewählten älteren Lebenszyklus. Sein Erfolg belegt sicheres `$ref` Verhalten, nicht Wire-Unterstützung vom Juli
. Der Treiber hält diese Ausnahme zusammen mit seinen übrigen Wire-Nachweisen fest.

## Aktualisierte Lückenmatrix

Jede Zeile behält die Formulierung des Kurzberichts für den jeweiligen Bereich bei. Die Zeilennummern im Kurzbericht beziehen sich
auf den geprüften Commit.

| Spezifikationsbereich | Vorher | Jetzt | Nachweis | Verbleibendes oder Hindernis |
| --- | --- | --- | --- | --- |
| Modernes Anfrage-Envelope und Versionsfehler | OK | OK | Kommentiertes Envelope in [erstem Server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) Prüfungen `-32022` mit `supported`/`requested` | Keiner |
| Muss der Client zuerst suchen? | FALSCH | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) sagt jetzt „dieser Client sucht zuerst“ und zeigt zwei gültige erste Anfragen; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) sendet `tools/list` in fünf Sprachen als erste moderne Anfrage | Keiner |
| Identitätsfelder gegenüber Authentifizierung | WIDERSPRÜCHLICH | OK | [Sicherheit](../02-Security/README.md) und [Grundlegende Konzepte](../01-CoreConcepts/README.md) stimmen überein: Identität ist ein SHOULD und eine Konvention des Beispiels. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Keiner |
| Stdio-Kompatibilität und Fallback | OBERFLÄCHLICH | OK | Eingefrorene Gegenstellen in [Lektion 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 Tests, einschließlich Schutzmaßnahmen für Remote-Beobachtungen) sowie TypeScript-, C-#, Rust- und Java-Ports. Berechtigungsfehler werden getrennt vom Fallback behandelt | Remote-Beobachtungen bestätigen keine gehostete Unterstützung vom Juli |
| Keine Sitzungen; vom Server ausgegebene Handles | OK | OK | „Claim-Ticket“-Formulierung in [3.17](../03-GettingStarted/17-stateless-core/README.md); das Handle von Aufrufer A wird Aufrufer B verweigert in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Keiner |
| Erforderliche HTTP-Header und veraltetes GET | OK | OK | Negative Header-Fälle wiederverwendet in [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), einschließlich `test_tools_list_without_mcp_name_passes` | Keiner |
| Spiegelung benutzerdefinierter Parameter und Gateway-Richtlinie | OBERFLÄCHLICH | OK | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): kommentierte, nicht geheime `region`, gültige/und ungültige Annotationen, Body-Abweichung; Python (44 Tests) und [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Die optionale APIM-Richtlinie wird nicht auf ein Live-Gateway angewendet (NICHT VERIFIZIERT; keine kostenpflichtigen Ressourcen) |
| Verworfene SSE-Antwort, Wiederholungsversuche | OBERFLÄCHLICH | OK | Gateway-Tests für verworfene Antworten (Eine neue Anfrage-ID wiederholt den Schreibvorgang nicht); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [Echtzeit-Traces](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Echtzeit-Traces verwenden In-Memory-Transporte |
| Subscriptions gegenüber Anfragebenachrichtigungen | OBERFLÄCHLICH | OK | [Lektion 3.19](../03-GettingStarted/19-subscriptions/README.md): Bestätigung, Filter, Subscription-ID, trennen und erneut lauschen, `test_graceful_close_then_relisten_and_refetch`; [Wire-Recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | nur Python |
| Cache-Felder und stabile Tool-Reihenfolge | OK | OK | Prüfungen für 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Keiner |
| Privater Cache, Paginierung, Wirtschaftlichkeit des Prompt-Caches | OBERFLÄCHLICH | OK | [Caching-Lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kalt/warm/abgelaufene Zähler, unterschiedliche Cursor, Wechsel des Aufrufers, eine `listChanged` Invalidierung; MRTR wird nie gecacht; Stabilität des Prompt-Präfixes separat gemessen); [TypeScript-Port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Die Stabilität des Prompt-Präfixes wird in Bytes gemessen, nicht anhand von Provider-Cache-Treffern |
| Ressourcen- und reservierte Fehler | OK | OK | Die Kurzübersicht zu Fehlern im [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) behandelt `-32021`, `-32002` älterer Server und den reservierten Bereich | Keine |
| Entfernte Methoden und veraltetes Logging | OK | OK | Hinweis zu Protokollebenen auf der Referenzkarte; `ping` und `logging/setLevel` geben `404` mit `-32601` in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) zurück | Keine |
| Trace-Propagation über den MCP-Hop | SHALLOW | OK | W3C-Assertions zu `traceparent`/`tracestate`/`baggage` in den Gateway-Tests; korrelierte Traces über zwei Prozesse hinweg in [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Es wird kein Exporter-Backend ausgeführt |
| MRTR und `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) weist einen unbekannten Wert zurück und beschränkt „nicht vorhanden bedeutet vollständig“ auf frühere Peers | Keine |
| URL-Modus-Elicitation | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): genaues Ziel, Einwilligung, kein Vorabruf, keine Geheimnisse in Frames, erneuter Versuch für das Ergebnis, kein `elicitation/complete`; Java-Parität [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Es wird kein Browser gestartet; das Ziel ist eine Loopback-Fixture |
| Roots/Sampling als Kompatibilitätskonzepte | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) behält seine URL und Weiterleitung bei; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) beginnt mit expliziten Argumenten; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) heißt „Ein Modell direkt aufrufen“ | Keine |
| Aushandlung generischer Erweiterungen | SHALLOW | OK | Dieselbe Anfrage mit und ohne Erweiterung in [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) und [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); der EMA-Ausweichpfad bei fehlender Unterstützung | Keine |
| Freigaberichtlinie für Erweiterungen | OUTDATED | OK | Experimental, Beta und Stable sowie Unterstützung auf Paket-, Wire- und Host-Ebene im [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Keine |
| Asynchrone Tasks | SHALLOW | OK | [Tasks-Lab](../05-AdvancedTopics/mcp-tasks/README.md): optionale Aktivierung, sofortige Antwort vs. Task, Neustart, Abfragen mit Jitter, `tasks/update`, Endergebnis, Abbruchabsicht, falscher Aufrufer; Python (21 Tests) und C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-Spezifikation festgelegt auf `ext-tasks@cc9aaac`; kein TypeScript- oder Rust-Tasks-Lab |
| MCP-Apps | OK | OK | Vergleich mit einem Host ohne Benutzeroberfläche in [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Keine |
| Verwaltete Authentifizierung für Unternehmen und M2M-Erweiterung | MISSING | OK | [Wahlmodul für Unternehmen](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sieben HTTP-Transkripte, Python (33 Tests) und TypeScript (13); drei unterschiedliche Zielgruppen, Zurückweisung einer falschen Zielgruppe und ein Ausweichpfad bei fehlender Unterstützung | Nur lokale Aussteller: echtes Entra und Okta, SAML-Assertions und das `server/discover` der Fixture sind UNVERIFIED |
| Skills, Serverkarten, Ereignisse | MISSING | OK | [Vergleichsseite](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) mit Phase und Datum; ein begrenztes Wahlmodul in [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 Tests); Karten- und Skill-Prüfungen in [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills werden nur auf Host-Seite getestet |
| OAuth, Ressourcenmetadaten, CIMD/DCR | OK | OK | Registrierungsreihenfolge unter [Sicherheit](../02-Security/README.md) angegeben; der DCR-Ausweichpfadtest bleibt erhalten | Keine |
| RFC-9207-Prüfungen auf Verwechslungen | OK | OK | Die Lektion verlinkt den Fall `flow.test.ts` und benennt die drei Aussteller | Keine |
| Scopes und Step-up | SHALLOW | OK | Vereinigung der Scopes, begrenzte Wiederholungsversuche, bei Ablehnung bleibt der bestehende Zugriff erhalten: Step-up-Tests für das Gateway | Kein PKCE-Browserablauf (UNVERIFIED) |
| Aktualisierungstoken und pfadbasierte Ausstellererkennung | SHALLOW | OK | Reihenfolge der pfadbezogenen Ausstellererkennung und ein abgelehntes Aktualisierungstoken in den Unternehmenstests; keines von beiden erweitert den Zugriff | Keine |
| Token-Durchleitung, Deputy, SSRF, Diebstahl von Handles | OK | OK | „Manipulation von Zustands-Handles“ für moderne Endpunkte unter [Sicherheit](../02-Security/README.md) | Keine |
| Tool-Poisoning, eingeschleuste Tool-Ausgabe, Lieferkette | SHALLOW | OK | Offline-Prüfung in [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): geänderte Beschreibung erfordert eine neue Genehmigung, Ausgabe bleibt Daten; Prüfungen des Tool-Designs | Keine |
| Registry/Erkennung/Veröffentlichung | SHALLOW | OK | Lokales `server.json` anhand eines festgelegten Schemas validiert; Paketidentität und Namespace abgeglichen; keine öffentliche Einreichung | Keine |
| Inspector, Verträge und Regression | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) umfasst jetzt 32 erforderliche SDK-Client-Szenarien und 37 erforderliche Fixture-Server-Szenarien, beibehaltene Wire-Aufzeichnungen und Negativkontrollen mit exakt erwarteten Fehlern für beide Rollen; [Ergebnisse der Nachverfolgung](#conformance-follow-up-december-5) | Der kanonische Server behält 29 mit `not implemented in lesson scope` gekennzeichnete Prüfungen bei; das fehlerfreie Ergebnis der Fixture zertifiziert ihn nicht. Ein Upstream-Client-Mock ist ausdrücklich veraltet; sieben informative Szenarien werden von diesem Treiber nicht unterstützt. Inspector 2.17.0 bleibt UNVERIFIED |
| Horizontale Skalierung, Serverless und Kosten/Latenz | SHALLOW | OK | [Lab mit zwei Replikaten](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separate Prozesse, gemeinsamer Speicher, ausgetauschtes Replikat, Latenz und korrelierte Traces (7 Tests) | Die ACA-Bereitstellung ist ein optionales Wahlmodul und wurde nicht ausgeführt (UNVERIFIED; kostenpflichtig) |
| Tool-Design und strukturierte Ergebnisse | SHALLOW | OK | [Tool-Design](../08-BestPractices/tool-design/README.md) (37 Tests): Array- und Skalar-Ausgaben, Schemafehler, begrenzte Komposition, lokales `$ref` | Die Tool-Auswahl des Modells verwendet einen deterministischen Stub, kein Live-Modell |
| Leerer Paginierungscursor | OK | OK | Leere und ausgelassene Cursor werden in [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) getrennt getestet | Keine |
| Sprachübergreifende Migration | INCONSISTENT | OK | Ein [gemeinsames Wire-Transkript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [Karten](../../../03-GettingStarted/20-migrate-legacy-peer/cards) je Sprache; [Kompatibilitätsmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) mit [datierten Learn-Aufzeichnungen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) und einer erwartungsgemäß nicht unterstützten modernen Probe | Go und Ruby dienen nur als Referenzhinweise; gehostete Foundry-Revisionen bleiben UNVERIFIED |
| Anleitung für Mitwirkende und Aktualität der Nachweise | OUTDATED | OK | [AGENTS.md](../AGENTS.md) verwendet 00–12, die C#-Zeile 2.4.1 und eine ausdrückliche Ablösungsregel | Keine |

## Abdeckung der normativen Checkliste

| Checklistenpunkt | Lektion | Test | Ergebnis |
| --- | --- | --- | --- |
| M1 Keine Sitzungen; Handles sind keine Autorisierung | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sicherheit](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (Aufrufer B wurde der Zugriff auf das Handle von Aufrufer A verweigert); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Getestet |
| M2 Kein initialize; `_meta` pro Anfrage; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [erster Server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Getestet |
| M3 `server/discover`; Regeln für stdio-Probes | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) und Ports | Getestet |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Getestet (Python) |
| M5 Kein `ping`/`logging/setLevel`; `logLevel` pro Anfrage | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Getestet |
| M6 Tasks optional aktivieren; get/update/cancel | [Tasks-Lab](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Getestet |
| M7 MRTR `input_required`, neue ID, opaker gebundener Zustand | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Getestet |
| M8 `resultType`; unbekannter Wert wird zurückgewiesen; fehlender Wert gilt nur für ältere Peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Getestet |
| M9 Keine SSE-Fortsetzung; neue ID; Replay-Sicherheit auf Anwendungsebene | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [Sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Getestet |
| m1 Aushandlung von Erweiterungen | [Tasks-Lab](../05-AdvancedTopics/mcp-tasks/README.md), [Beta-Wahlmodul](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Getestet |
| m2 W3C-Trace-Schlüssel in `_meta` | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [zwei Replikate](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Getestet |
| m3 Deterministische Reihenfolge von `tools/list` | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Getestet |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; keine Zugangsdaten | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Getestet |
| m5 `ttlMs`/`cacheScope`; private Caches; TTL ist kein Abfrageintervall | [Caching-Lab](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Getestet |
| m6 Fehlende Ressourcen-`-32602`; altes `-32002` akzeptieren | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` getestet; das Akzeptieren von `-32002` wird vermittelt (keine Fixture für einen alten Ressourcenserver) |
| m7 RFC 9207 `iss` | [Sicherheit](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; Unternehmenstests | Getestet |
| m8 DCR `application_type` | [Sicherheit](../02-Security/README.md), [Unternehmenstranskript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth`-DCR-Test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getestet |
| m9 Nach Aussteller indizierte Zugangsdaten | [Sicherheit](../02-Security/README.md) | `flow.test.ts`; Unternehmenstests mit Python und TypeScript | Getestet |
| m10 JSON Schema 2020-12; beliebiger JSON-Wert; kein Netzwerk `$ref`; begrenzte Komposition | [Tool-Design](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); Tests für Ausgabeschemas in 3.20 | Getestet |
| m11 Kein `elicitation/complete`; URL-Modus für sensible Eingaben | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Getestet |
| m12 Fehlerzuordnung | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020`-Gateway, `-32021`-Tasks, `-32022` 3.17 | Getestet; „nie `-32002` oder `-32042` ausgeben“ wird vermittelt |
| D1 Roots, Sampling, Protokoll-Logging | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ersetzungen getestet: explizite Ablehnung des Handles in `test_advanced.py`; `logLevel` pro Anfrage in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Ersetzungen getestet; das Eignungsdatum 2027-07-28 wird vermittelt, aber kein Versprechen zur Entfernung |
| D2 Altes HTTP+SSE | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Veraltetes unverhülltes `404` in `05-AdvancedTopics/tests/conftest.py` | Getestet |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Keine | Vermittelt: Derzeit sendet kein Beispiel Sampling |
| D4 DCR nur aus Kompatibilitätsgründen | [Sicherheit](../02-Security/README.md) | DCR-Fallback-Test beibehalten | Getestet |
| PR 2710 numerische Grenzen | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Keine | Vermittelt: eine Korrektur am Schemagenerator ohne Laufzeitoberfläche |
| SEP-2596-Lebenszyklus, SEP-1850-Prozess | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Keine | Als Prozess vermittelt, nicht als RPCs |
| SEP-2207-Aktualisierungstokens | [Enterprise-Wahlmodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test für abgelehntes Aktualisierungstoken | Getestet |
| SEP-2350-Anhäufung von Berechtigungsbereichen | [Gateway-Labor](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Step-up-Tests | Getestet |
| SEP-2351-Reihenfolge der AS-Metadaten | [Enterprise-Wahlmodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test für Issuer mit Pfad | Getestet |
| PR 2463 Liste = autorisierte Menge, darf leer sein | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [Caching-Labor](../04-PracticalImplementation/caching/README.md) | Aufruferwechsel in `test_caching.py` | Vermittelt; Listen pro Aufrufer werden getestet, eine leere autorisierte Liste nicht |
| Paginierung: leerer Cursor, ein Berechtigungsbereich, Jitter/Backoff | [Paginierung](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Getestet |
| Abbruch und HTTP-Framing | [Protokollfunktionen](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` leer) | Getestet |
| SSE-Keep-alives, `X-Accel-Buffering: no` | [Protokollfunktionen](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Getestet |
| stdio-Lebensdauer, Herunterfahren, Eindeutigkeit von Anfrage-IDs | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [Echtzeit](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Tests zum Schließen von stdin; Test der Anfrage-ID in [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Getestet |
| Keine Geheimnisse in Formularen; Roots setzen nichts durch; Abschlüsse auf 100 begrenzt | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tests auf Geheimnisse in Frames in `test_url_mode.py` | Formulare getestet; die Obergrenze von 100 wird vermittelt (kein Kursbeispiel implementiert Abschlüsse) |
| SEP-2484 ist ein SEP-Gate | [Conformance-README](../.github/conformance/README.md) | Keine | Vermittelt |
| Erweiterung: Apps (stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Vorhandenes Apps-Hostprojekt | Vermittelt mit Vergleich zu einem Host ohne UI |
| Erweiterung: EMA, Client Credentials (stabil) | [Enterprise-Wahlmodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getestet (lokale Issuer) |
| Erweiterung: Tasks (Beta) | [Tasks-Labor](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ist die Aufgaben-ID; Abbrechen bedeutet nicht Abschließen | Getestet |
| Erweiterung: Skills, Server Cards, Events (Beta) | [Vergleichsseite](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Getestet (Wahlmodul) |
| Erweiterung: Experimentell | [Vergleichsseite](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Keine | Vermittelt: Revisionen festlegen, nur Wahlmodule |

## Zusammenfassung der Änderungen

| Kurzabschnitt | Punkt | Änderungen | Dateien | Tests | Ergebnis |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lücke 1: privates Caching | Cache-Client mit zwei Prinzipalen; eine `listChanged`-Invalidierung; MRTR wird nie gecacht | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Bestanden |
| §1, §6.2 | Lücke 2: lauschen und wiederherstellen | Lektion 3.19 mit zwei erfassten Streams, erneutem Lauschen und einem Operationsschlüssel | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Bestanden |
| §1, §6.3 | Lücke 3: dauerhafte Tasks | Tasks-Labor in Python und C# (Tasks-Paket 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Bestanden |
| §1, §6.5 | Lücke 4: Gateway | `x-mcp-header`-Spiegelung, authentifizierte Richtlinie, Step-up und W3C-Trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Bestanden |
| §1, §6.7 | Lücke 5: Migrations-Gate | Lektion 3.20 mit eingefrorenen Peers in fünf Sprachen | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Bestanden |
| §2 | SDK-Migrationskarten | Karten für TypeScript, Python, C#, Rust und Java; Referenzhinweis zu Go/Ruby; Hinweise zu Stufen und Tools | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Testsuiten aus Lektion 3.20 | Bestanden |
| §2, §4 | C# 2.4.1 | Pins nach Regressionstests von 2.4.0 aktualisiert; Tasks-Paket hinzugefügt | `.csproj`-Dateien in den Modulen 03–05 | NuGet-Testsuiten | Bestanden |
| §3 | Zeilen der Lückenmatrix | Alle 36 Zeilen sind jetzt OK und mit Hinweisen zu verbleibenden Punkten versehen | Siehe [Lückenmatrix](#updated-gap-matrix) | Wie aufgeführt | Bestanden |
| §4 | Bereitschaftsprüfung für 3.18 | Prüfung wartet auf eine echte Antwort; keine Assertion abgeschwächt | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Lauf in §10 | Bestanden |
| §4 | Java- und Rust-Parität | Java-Fixtures nur für den Kern von 3.17/3.18 und der Java-Port des alten Peers für 3.20; Rust 3.17 mit der Discover-Auswahl | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- und Cargo-Testsuiten | Bestanden |
| §4 | Hinweise zu gehosteten Diensten | Foundry-Seiten weisen darauf hin, dass die Revision eines gehosteten Endpunkts nicht attestiert ist | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Keine (Prosa) | Erledigt |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Alte Navigationsbezeichnungen außer Gebrauch genommen, URLs beibehalten; Lebenszyklus-Sätze neu formuliert | Lektions-READMEs | Keine (Prosa) | Erledigt |
| §5 | Echtzeit und Sidecars | „Später noch einmal fragen“, „Sag mir Bescheid, wenn es sich ändert“, „Sag mir, wie es läuft“ nebeneinander, je ein Fehler-Trace | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Bestanden |
| §6.4 | Einwilligung im URL-Modus | Formular- vs. URL-Modus, genaues Ziel, Einwilligung, kein Vorabruf, Wiederholung bei unklarem Ergebnis | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Bestanden |
| §6.6 | Discover bedeutet nicht Vertrauen | Registry, Server Cards, `server/discover` und `tools/list` verglichen; lokales `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Bestanden |
| §6.8 | Enterprise-Wahlmodul | Benutzerdelegierung, M2M, EMA ID-JAG, drei Zielgruppen, Fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Bestanden |
| §6.9 | Zwei Replikate | Getrennte Prozesse, gemeinsamer Store, wiederverwendetes Replikat, Latenz und Traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Bestanden; ACA NICHT VERIFIZIERT |
| §3 | Tool-Design | Strukturierte Ergebnisse und Schemasicherheit | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Bestanden |
| §3 | Beta-Erweiterungen | Vergleich mit gekennzeichneten Stufen und ein Events-Wahlmodul | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Bestanden |
| §3, §7 | Conformance-Gate | Festgelegte Client- und Server-Testsuiten; Negativkontrollen; Korrekturen für Streaming/Identität/Origin im kanonischen Server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [Gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 Client-Szenarien, 37 Fixture-Server-Szenarien, beide Negativkontrollen und Gateway-Regressionstests | Fixture besteht ohne Probleme; das Unterrichtsbeispiel behält 29 ausdrücklich abgegrenzte Baseline-Prüfungen bei |
| §7 Später | Datierte Remote-Beobachtungen | Eine abgelehnte Discovery-Prüfung im Juli aufgezeichnet und eine unabhängig ausgewählte Legacy-Verbindung, die 2025-06-18 aushandelte; keine Zugangsdaten oder Tool-Aufrufe | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Fünf `RemoteObservationTests` in der 25 Tests umfassenden Migrationssuite; nur lokale Peers und gespeicherte Frames | Bestanden; keine Aussage zur Unterstützung im Remote-Dienst im Juli |
| §8 | Abdeckung | Jeder Checklistenpunkt zugeordnet | Siehe [Abdeckung](#coverage-of-the-normative-checklist) | Wie aufgeführt | Erledigt |
| §0.7 | Hinweise für Mitwirkende | Umfang 00–12, datierte SDK-Tabelle, Ablösungsregel | [AGENTS.md](../AGENTS.md), [Änderungsprotokoll](../changelog.md) | Keine (Prosa) | Erledigt |
| §10 | Korrektur der Testsammlung | Unverhülltes `pytest` in Modul 05 führt nur die Modultestsuite aus | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 bestanden | Bestanden |

## Definitionen für den Abschluss der Roadmap

| Phase | Definition für den Abschluss | Status |
| --- | --- | --- |
| Jetzt | Keine universelle Handshake- oder Erster-Aufruf-Behauptung im Lernpfad | Erfüllt: Inspector- und Client-Lektionen neu geschrieben; gemeinsames Transkript sendet zuerst `tools/list` |
| Jetzt | Der Cache-Test schlägt fehl, wenn Schlüssel zwischen Prinzipalen geteilt werden | Erfüllt: `test_caching.py`-Partitionierungs- und Aufruferwechseltests |
| Jetzt | CI nennt die genaue Upstream-Version, Revision und das Szenario; ein negatives Fixture lässt den Job fehlschlagen | Erfüllt: `conformance.yml` legt Version, Revision und Anforderungssatz fest; `broken_server.py` lässt `sep-2575` fehlschlagen. [GitHub-Actions-Nachweis](#observed-github-actions) für die angegebene Revision |
| Jetzt | .NET-Patch bewertet | Erfüllt: 2.4.1 überprüft und Pins aktualisiert |
| Als Nächstes | Zwei separate Datenströme erfasst | Erfüllt: 3.19-Wire-Recorder |
| Als Nächstes | Eine Aufgabe übersteht einen Neustart des Clients; Aufgaben werden ohne Opt-in nicht verwendet | Erfüllt: `test_tasks.py` |
| Als Nächstes | Header/Body-Konsistenz und Identität überprüft | Erfüllt: Gateway-Tests |
| Als Nächstes | Kein Test benötigt Produktionsanmeldedaten | Nur lokale Aussteller, Loopback-Peers und eingefrorene Daten |
| Später | Kompetenzmatrix mit Nachweisen oder einem Grund für UNVERIFIED in jeder Zelle | Erfüllt: [Kompetenzmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Später | Datierte Remote-Beobachtungen | Für den öffentlichen Learn-Endpunkt erfüllt: [UTC-datierte Frames und Reproduktion](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) trennen den erwartungsgemäß nicht unterstützten Juli-Test vom Katalog vom 18.06.2025. Foundry- und interaktive Hosts bleiben UNVERIFIED |
| Später | Beta-Erweiterungen und das Ziel März 2027 nach der Veröffentlichung erneut prüfen | Zurückgestellt, bis eine getaggte stabile Revision vorliegt, wie im Briefing gefordert |

### Abgeglichene Implementierungsabnahme

Das Server-Smoke-Gate der Phase „Jetzt“ war nicht die gesamte Empfehlung aus §3. Die
Nachbereitung liefert den szenariobewussten SDK-Client, alle 32 erforderlichen Client-
Szenarien, einen separaten Client-CI-Job und gespeicherte Ergebnisse. Die
[Konformitätseinschränkungen](../.github/conformance/README.md#read-the-results-with-care)
trennen weiterhin die Abdeckung des vollständigen Fixtures vom kanonischen Basket-Server sowie
nicht unterstützte Informationsszenarien von erforderlichen Fehlern.

Zuvor offene Implementierungspunkte wurden anhand ihrer Commits
und Ausführungsnachweise abgeglichen. Das Übersetzungs-Tracking ist auf Wunsch des Benutzers ausgeschlossen,
da Übersetzungen automatisch generiert werden.

## Offene Entscheidungen und Standardwerte

Die Betreuer sollten diese Standardwerte bestätigen.

1. **Erforderliches Interoperabilitäts-Gate:** Python plus TypeScript. Das kanonische
   Konformitätsziel ist der Python-Server aus Lektion 3.17.
2. **Garantierte Erweiterungen:** Apps (Stabil) und Tasks (Beta). Alles andere ist
   freiwillig.
3. **Bezahlte Cloud-Bereitstellung:** freiwillige Option, kein bewertetes Ergebnis.
4. **Keine Zusage für jede Zelle:** Die Einschränkungen der Java-Erweiterung, die beiden gehosteten
   Hinweise und das fehlende Go-Modul sind in der Kompetenzmatrix aufgeführt.
5. **Konformitäts-Pin:** Im Briefing wurde v0.1.16 genannt, das vor dem Juli-Anforderungssatz
   liegt. Das Gate pinnt auf `0.2.0-alpha.12` bei `c37eec8` mit
   `--requirements 2026-07-28`. Ersetze es durch die erste stabile Version, die
   den Juli-Anforderungssatz enthält.

### Hinweise für Betreuer

- TypeScript, C# und Rust `Auto` fallen zurück auf `initialize` nach einem stdio
  `-32010`. Die Labs verhindern diese Herabstufung; diese Absicherung ist eine Übung und keine
  Spezifikationsregel. Bisher wurde kein Upstream-Issue eröffnet.
- Der interne npm-Proxy erscheint in den `resolved` URLs einiger Lockfiles.
- Aspire- und Foundry-Beispiele ziehen weiterhin ältere MCP-Pakete transitiv ein.
- `openai==3.61.0` (Ein Upstream-Dependabot-Pin) war nicht im
  Mirror des Build-Rechners; die CI-Installation von Modul 05 ließ sich lokal nicht reproduzieren.
- markdownlint (Standardregeln) zeigen im Vergleich zum Basis-
  Commit keine neuen Regelverstöße, abgesehen von der Zeilenlänge (MD013, der bestehenden Baseline,) und einem MD034 in
  `08-BestPractices/tool-design/README.md`. Diese unveränderte E-Mail-Adresse ist beabsichtigt:
  `test_lesson_readme_lists_every_fixture_request` Sie prüft, ob die README
  jede Fixture-Anfrage wortgetreu enthält.

## UNVERIFIED-Punkte

| Punkt | Grund |
| --- | --- |
| Lokale Windows-Ausführungen mit Python 3.13.17 | Lokal war nur 3.13.14 verfügbar; der beobachtete Linux-Workflow ist für 3.13.17 konfiguriert |
| Öffentliche npm- und PyPI-Wiederherstellungen | Die Wiederherstellungen verwendeten einen internen Mirror |
| Informative Szenarien des Client-Gates | Sieben nicht implementierte Erweiterungs-/Fälle nach der Veröffentlichung bleiben als nicht unterstützt erhalten und werden nicht für Juli bewertet. Die erforderlichen Szenarien werden getestet |
| Inspector 2.17.0 | Erfordert eine interaktive Browsersitzung |
| APIM-Richtlinie | Nicht angewendet; würde ein kostenpflichtiges Gateway erfordern |
| ACA-Bereitstellung mit zwei Replikaten | Freiwillige, kostenpflichtige Option |
| Echtes Entra oder Okta, SAML, PKCE-Browser-Flow | Absichtlich nur lokale Aussteller |
| Lokale Rust-Beispiele für Windows, die einen C-Compiler benötigen | Kein Compiler auf dem lokalen Rechner; ihre Beispiel-CI-Jobs liefen unter Linux bei der angegebenen Revision erfolgreich |
| Integration des Module-10-AI-Toolkit-Hosts | Der Offline-CI-Job des Beispiels war erfolgreich; damit wird der echte AI-Toolkit-Host nicht getestet |
| Gehostete Foundry-Revisionen und Interoperabilität mit interaktiven Hosts | Die datierte Remote-Beobachtung umfasst nur den öffentlichen Learn-Endpunkt und den Python-SDK-Client; es wurden weder ein Mandantenendpunkt noch echte Anmeldedaten, Inspector oder VS Code verwendet |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` von einem echten Peer | Die Testsuite verwendet das SDK direkt; kein eingefrorener Peer sendet diese Fehler, daher deckt ein Stub-Transport sie ab |
| Tasks-Spezifikation über `ext-tasks@cc9aaac` | Die Beta-Erweiterung kann sich ändern |
| Tasks in TypeScript oder Rust; Rust 3.18; Nicht-Python-Abonnements | Außerhalb der im Briefing geforderten Sprachen |

## Nachbereitung der Übersetzung

Auf Wunsch des Benutzers ausgeschlossen: Übersetzungen werden automatisch generiert.
Es wurden keine übersetzten Dateien oder Übersetzungskonfigurationen geändert.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->