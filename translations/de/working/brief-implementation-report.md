# Bericht zur Umsetzung der Produktionslücken

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Berichtsdatum:** 2026-12-05.
**Briefing:** „MCP für Einsteiger: Wo der aktuelle Kurs vor dem Produktionseinsatz Lücken hat“,
geprüft am `063e064` anhand der stabilen Revision 2026-07-28.
**Branch-Basis:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Umfang:** englischsprachige Quellen in den Modulen 00–12, Stammverzeichnisdokumente und CI. Keine Datei unter
`translations/` oder `translated_images/` wurde geändert.

> [!NOTE]
> Dieser Bericht ersetzt die Aussagen zu offenen Lücken in
> [dem Migrationsinventar vom 2026-07-28](mcp-2026-07-28-migration.md) dort, wo die beiden
> voneinander abweichen. Dieses Inventar bleibt als datierte Prüfprotokollhistorie unverändert erhalten.

## So sind die Ergebnisse zu lesen

**Die fehlende Client-/Server-Prüfung ist jetzt implementiert.** Abgleich mit dem Plan
ergab am 5. Dezember, dass die ursprüngliche Prüfung nur Server testete. Die Folgearbeiten
ergänzen alle 32 erforderlichen Upstream-Client-Szenarien und einen negativen Client; die
Belege bleiben erhalten. Die 36 Matrixzeilen sind gemäß den unten genannten Lehr-/Fixture-
Kriterien OK, stellen jedoch keine Zertifizierung der Produktionsreife dar. Fünf kanonische
Serverfehler wurden behoben; **29 bleiben ausdrücklich als nicht
im Umfang der Lektion implementiert**.

- **Getestet** bedeutet, dass ein eingecheckter Test das Verhalten prüft und in der
  unten beschriebenen Umgebung bestanden wurde.
- **Vermittelt** bedeutet, dass eine Lektion die Regel erklärt, aber kein Kursbeispiel eine
  ausführbare Oberfläche dafür bietet. Der Grund wird angegeben.
- **NICHT VERIFIZIERT** bedeutet, dass eine Prüfung nicht ausgeführt wurde; der Grund wird angegeben.
- Ein OK-Status in der Lückenmatrix bedeutet, dass die im Briefing empfohlene Maßnahme
  umgesetzt wurde und die zugehörige Fixture oder der Test bestanden wurde. Er bescheinigt nicht jede
  Implementierung im Kurs.

## Umgebung

| Werkzeug | Verwendete Version | Zielversion im Repository |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (auf dem Buildcomputer nicht verfügbar; für den exakten Patch NICHT VERIFIZIERT) |
| `mcp` (Python-SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream-Konformität | `@modelcontextprotocol/conformance@0.2.0-alpha.12` bei `c37eec8` | Siehe [Konformitäts-Pin](#open-decisions-and-defaults) |

Alle lokalen Durchläufe erfolgten unter Windows 11. Pakete wurden über einen internen Mirror abgerufen; daher ist ein
Abruf über npm oder PyPI öffentlich NICHT VERIFIZIERT.

Die oben genannte lokale Umgebung unterscheidet sich von den
[beobachteten GitHub-Actions-Läufen](#observed-github-actions). Die
[datierten Remote-Beobachtungen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
verwendeten denselben Python-Client, ohne Anmeldedaten oder Tool-Aufrufe.

## Reproduktion von Abschnitt 10

| Befehl | Ergebnis |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 Tests OK, einschließlich Akzeptanz von localhost/127.0.0.1 als Origin und Ablehnung externer Origins |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 Tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 bestanden |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 bestanden |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 bestanden |

Alle fünf Befehle wurden am 5. Dezember nach den Änderungen an den Remote-Beobachtungen erneut ausgeführt.
Nach der Änderung für Loopback-Origin wurden die Protokolltests zu 3.17 und beide Upstream-
Serverläufe erneut ausgeführt: Der Lektionsserver hat 29 bekannte, 0 unerwartete und 0 veraltete
Baseline-Prüfungen; die Referenz-Fixture besteht alle 37 erforderlichen Szenarien
ohne Baseline. Die erweiterte Migrationssuite bestand separat **25 Tests,
21 Untertests**; Ihre fünf Beobachtungstests verwenden ausschließlich Loopback oder eingefrorene Frames.

Die HTTP-Bereitschaftsprüfung für 3.18 läuft beim ersten, noch kalten Durchlauf nicht mehr in einen Timeout. Die Korrektur
befindet sich in [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
keine Assertion wurde abgeschwächt.

### Beispiel-CI und Sprach-Suites

Der Beispiel-Runner ist [`samples_ci.py`](../../../.github/scripts/samples_ci.py), gesteuert
durch [`samples.json`](../../../.github/samples.json). Seine eigenen Unit-Tests bestehen (55 OK,
einschließlich der Auswahl der Offline-Migrationssuite, wenn sich eine Remote-Aufzeichnung ändert).
Dies sind Ergebnisse einzelner Suites, keine kursweite Bestehensquote.

| Ökosystem | Ergebnis | Nicht ausgeführt, und warum |
| --- | --- | --- |
| npm (TypeScript) | Bestanden | Keine |
| pip (Python) | Bestanden | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NICHT VERIFIZIERT (benötigt den Host des AI Toolkit). Der Suite-Befehl von Modul 05 besteht (33 bestanden), aber die CI-Installation ist NICHT VERIFIZIERT, weil der Mirror hinterherhinkt `openai==3.61.0`, ein Upstream-Dependabot-Pin |
| NuGet (.NET) | Bestanden | Keine |
| Maven (Java) | Bestanden | Keine |
| Cargo (Rust) | Bestanden | `03-llm-client` und der `06-http-streaming` HTTP-Server benötigen für `ring`/`aws-lc-sys`einen C-Compiler; auf diesem Computer NICHT VERIFIZIERT |
| Upstream-Konformität | Folgende lokale Durchläufe: 32 erforderliche Client-Szenarien bestanden (402 Prüfungen); 37 erforderliche Fixture-Server-Szenarien bestanden; beide negativen Kontrollen schlugen genau wie erwartet fehl; der kanonische Server hat 29 bekannte, 0 unerwartete und 0 veraltete Fehler | Frühere GitHub-Actions-Läufe bei `def2bac38` deckten nur Server und 34 kanonische Fehler ab; sie bestätigen die Folgearbeiten nicht |

Ein einfaches `pytest` in `05-AdvancedTopics` wurde früher zum rekursiven Erfassen der Laborverzeichnisse verwendet
wobei `client.py` und `server.py` Namen kollidieren.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) beschränkt es jetzt darauf
auf die Modulsuite, entsprechend dem CI-Befehl. Die Labs behalten ihre eigenen
`unittest` Befehle.

### Beobachtete GitHub-Actions-Läufe

Der [Konformitätslauf](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
wurde erfolgreich abgeschlossen am **2026-12-05 um 01:58:02 UTC** für
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Die Protokolle zeigen:

- Kanonischer Server: 34 als bekannt in der Baseline erfasste Fehler, 0 unerwartete, 0 veraltete.
- Fixture-Server: keine fehlgeschlagenen erforderlichen Prüfungen.
- Negative Fixture: Exit-Code 1 genau bei den drei erwarteten Versionsprüfungen.

Der [Beispiel-CI-Lauf](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
für dieselbe Revision wurde erfolgreich abgeschlossen am **2026-12-05 um 02:08:12 UTC**:
alle **58 Jobs** waren erfolgreich (Auswahl plus 57 Beispieljobs). Dazu gehören die
TypeScript-Authentifizierungstests, Wire-Treiber, Python-/.NET-Verträge und Java-/Rust-Suites.
Der Workflow lief auf `ubuntu-24.04`; die fünf Sprachjobs zu Lektion 3.20, einschließlich
der neuen Offline-Tests für Remote-Beobachtungen, bestanden. Dies sind Ergebnisse von Workflow-Jobs,
keine kursweite Bestehensquote für Testfälle.

Diese Läufe ersetzen die früheren Belege unter `da9ffd081`, einschließlich des im Bericht erwähnten
früheren Vorbehalts zur ausstehenden Linux-Verifizierung. Sie gelten nur für die angegebene Revision;
weder ein noch ausstehender Job noch ein erfolgreicher Lauf einer früheren Revision bestätigt einen neueren Commit.

### Konformitäts-Nachprüfung, 5. Dezember

Die neue [Client-Prüfung](../.github/conformance/README.md#sdk-client-and-negative-client)
hat keine Fehler-Baseline. Alle 32 erforderlichen Szenarien bestehen, einschließlich der
negativen Issuer-Fälle, Scope-Erweiterung, Metadaten, Header-Spiegelung und MRTR.
Sieben weitere informative Szenarien werden von diesem
Treiber ausdrücklich nicht unterstützt; ihre Upstream-Fehler werden separat aufbewahrt.

Der Client mit fehlenden Metadaten schlägt nur bei
`request-metadata:sep-2575-client-populates-meta`fehlenden Ergebnissen fehl. Sieben Runner-Tests prüfen
fehlende Ergebnisse, unerwartete Erfolge und falsche Fehler. Zwei Tests mit echten Gateways
prüfen den reparierten Subscription-Stream und Identitätsmetadaten. Alle fünf Befehle aus §10
behalten nach den Änderungen ihre aufgezeichneten Erfolgszahlen bei.

Die kanonische Baseline sank von 34 auf 29, nachdem gepufferte Listen-
Antworten repariert, Versionsmetadaten für Replikate ergänzt und Origins zugelassen wurden, die ausschließlich Loopback verwenden
in den HTTP-Sprachimplementierungen für 3.17.
Jeder verbleibende Eintrag ist als `not implemented in lesson scope`gekennzeichnet; das
Beispiel mit dem Zwei-Tool-Korb stellt diese Upstream-Fixture-Funktionen nicht bereit.
Separat besteht die vollständige Referenz-Fixture alle 37 erforderlichen Serverszenarien
ohne Baseline. Dieses Fixture-Ergebnis zertifiziert nicht das Lektionsbeispiel.

Der gepinnte `json-schema-ref-no-deref` Client-Mock erfordert einen ausdrücklich
ausgewählten älteren Lifecycle. Sein Erfolg belegt sichere `$ref` Verarbeitung, nicht Wire-
Unterstützung für Juli. Der Treiber dokumentiert diese Ausnahme zusammen mit seinen sonstigen Wire-Belegen.

## Aktualisierte Lückenmatrix

Jede Zeile behält die Formulierung des Briefings für den jeweiligen Bereich bei. Die Zeilennummern im Briefing beziehen
sich auf den geprüften Commit.

| Spezifikationsbereich | Vorher | Jetzt | Belege | Verbleibende Lücke oder Hindernis |
| --- | --- | --- | --- | --- |
| Modernes Request-Envelope und Versionsfehler | OK | OK | Kommentiertes Envelope in [erstem Server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) Prüfungen `-32022` mit `supported`/`requested` | Keine |
| Muss der Client zuerst eine Entdeckung durchführen? | FALSCH | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) sagt jetzt „dieser Client führt zuerst eine Entdeckung durch“ und zeigt zwei gültige erste Requests; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) sendet `tools/list` als ersten modernen Request in fünf Sprachen | Keine |
| Identitätsfelder und Authentifizierung | WIDERSPRÜCHLICH | OK | [Security](../02-Security/README.md) und [Core Concepts](../01-CoreConcepts/README.md) stimmen überein: Identität ist ein SHOULD und eine Konvention der Beispielimplementierung. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Keine |
| Stdio-Kompatibilität und Fallback | OBERFLÄCHLICH | OK | Eingefrorene Peers in [Lektion 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 Tests, einschließlich Schutzmaßnahmen für Remote-Beobachtungen) sowie TypeScript-, C-#, Rust- und Java-Ports. Berechtigungsfehler werden getrennt vom Fallback behandelt | Remote-Beobachtungen bestätigen keine Unterstützung für gehostetes Juli |
| Keine Sitzungen; vom Server ausgegebene Handles | OK | OK | Formulierung „Claim-Ticket“ in [3.17](../03-GettingStarted/17-stateless-core/README.md); Handle von Aufrufer A wird Aufrufer B verweigert in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Keine |
| Erforderliche HTTP-Header und veraltetes GET | OK | OK | Negative Header-Fälle wiederverwendet in [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), einschließlich `test_tools_list_without_mcp_name_passes` | Keine |
| Spiegelung benutzerdefinierter Parameter und Gateway-Richtlinie | OBERFLÄCHLICH | OK | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): annotierte, nicht geheime `region`, gültige/und ungültige Annotationen, Abweichung im Body; Python (44 Tests) und [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Die optionale APIM-Richtlinie wird nicht auf ein Live-Gateway angewendet (NICHT VERIFIZIERT; keine kostenpflichtigen Ressourcen) |
| Verworfene SSE-Antwort, Wiederholungen | OBERFLÄCHLICH | OK | Gateway-Tests für verworfene Antworten (eine neue Request-ID wiederholt den Schreibvorgang nicht); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [Echtzeit-Traces](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Echtzeit-Traces verwenden In-Memory-Transporte |
| Subscriptions und Request-Benachrichtigungen | OBERFLÄCHLICH | OK | [Lektion 3.19](../03-GettingStarted/19-subscriptions/README.md): Bestätigung, Filter, Subscription-ID, trennen und erneut abonnieren, `test_graceful_close_then_relisten_and_refetch`; [Wire-Recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | nur Python |
| Cache-Felder und stabile Tool-Reihenfolge | OK | OK | 3.17-Prüfungen; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Keine |
| Privater Cache, Paginierung, Prompt-Cache-Ökonomie | OBERFLÄCHLICH | OK | [Caching-Lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kalt/warm/abgelaufene Zähler, unterschiedliche Cursor, Aufruferwechsel, eine `listChanged` Invalidierung, MRTR nie zwischengespeichert, Stabilität des Prompt-Präfixes separat gemessen); [TypeScript-Port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Die Stabilität des Prompt-Präfixes wird in Bytes gemessen, nicht anhand von Cache-Treffern beim Provider |
| Ressourcen- und reservierte Fehler | OK | OK | Fehler-Kurzübersicht in [dem Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) behandelt `-32021`, alte Server `-32002` und den reservierten Bereich | Keine |
| Entfernte Methoden und veraltetes Logging | OK | OK | Hinweis zur Protokollebene auf der Referenzkarte; `ping` und `logging/setLevel` Rückgabe `404` mit `-32601` in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Keine |
| Trace-Weitergabe über den MCP-Hop | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` Assertions in den Gateway-Tests; korrelierte Traces über zwei Prozesse hinweg in [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Es wird kein Exporter-Backend ausgeführt |
| MRTR und `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) weist einen unbekannten Wert zurück und beschränkt „nicht vorhanden bedeutet vollständig“ auf frühere Peers | Keine |
| URL-Modus für die Anforderungsauslösung | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): exaktes Ziel, Zustimmung, kein Vorabruf, kein Geheimnis in Frames, Wiederholung zur Ermittlung des Ergebnisses, kein `elicitation/complete`; Parität mit Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Es wird kein Browser gestartet; das Ziel ist eine Loopback-Fixture |
| Roots/Sampling als Kompatibilitätskonzepte | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) behält seine URL und Weiterleitung bei; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) stellt explizite Argumente voran; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) ist „Ein Modell direkt aufrufen“ | Keine |
| Generische Aushandlung von Erweiterungen | SHALLOW | OK | Dieselbe Anfrage mit und ohne Erweiterung in [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) und [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); der EMA-Fallback bei Nichtunterstützung | Keine |
| Richtlinie zur Veröffentlichung von Erweiterungen | OUTDATED | OK | Experimental, Beta und Stable sowie Unterstützung durch Paket, Wire-Protokoll und Host in [dem Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Keine |
| Async Tasks | SHALLOW | OK | [Tasks-Lab](../05-AdvancedTopics/mcp-tasks/README.md): Opt-in, sofortige Ausführung oder Task, Neustart, Abruf mit Jitter, `tasks/update`, terminales Ergebnis, Abbruchabsicht, falscher Aufrufer; Python (21 Tests) und C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-Spezifikation festgelegt auf `ext-tasks@cc9aaac`; kein TypeScript- oder Rust-Tasks-Lab |
| MCP Apps | OK | OK | Vergleich mit Host ohne UI in [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Keine |
| Unternehmensweite verwaltete Authentifizierung und M2M-Erweiterung | MISSING | OK | [Optionale Enterprise-Übung](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sieben HTTP-Transkripte, Python (33 Tests) und TypeScript (13); drei unterschiedliche Zielgruppen, Zurückweisung falscher Zielgruppen und ein Fallback bei Nichtunterstützung | Nur lokale Aussteller: echtes Entra und Okta, SAML-Assertions und die Fixture- `server/discover` sind UNVERIFIED |
| Skills, Server Cards, Events | MISSING | OK | [Vergleichsseite](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) mit Phase und Datum; eine begrenzte optionale Übung in [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 Tests); Karten- und Skill-Prüfungen in [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills werden nur hostseitig getestet |
| OAuth, Ressourcenmetadaten, CIMD/DCR | OK | OK | Reihenfolge der Registrierung angegeben in [Sicherheit](../02-Security/README.md); der DCR-Fallback-Test bleibt erhalten | Keine |
| RFC 9207-Prüfungen auf Verwechslungen | OK | OK | Die Lektion verknüpft den `flow.test.ts` Fall und nennt die drei Aussteller | Keine |
| Scopes und Step-up | SHALLOW | OK | Vereinigung der Scopes, begrenzte Wiederholungen, Ablehnung lässt bestehenden Zugriff bestehen: Gateway-Step-up-Tests | Kein PKCE-Browserablauf (UNVERIFIED) |
| Refresh-Tokens und pfadbasierte Ermittlung des Ausstellers | SHALLOW | OK | Reihenfolge der pfadgebundenen Ermittlung des Ausstellers und ein abgelehntes Refresh-Token in den Enterprise-Tests; keines von beiden erweitert den Zugriff | Keine |
| Token-Passthrough, Deputy, SSRF, Handle-Diebstahl | OK | OK | „State-Handle-Hijacking“ für moderne Endpunkte in [Sicherheit](../02-Security/README.md) | Keine |
| Tool-Vergiftung, eingeschleuste Tool-Ausgabe, Lieferkette | SHALLOW | OK | Offline-Prüfung in [Ermitteln vs. Vertrauen](../06-CommunityContributions/discover-vs-trust/README.md): geänderte Beschreibung erfordert eine erneute Genehmigung, Ausgabe bleibt Daten; Tool-Design-Prüfungen | Keine |
| Registry/Ermittlung/Veröffentlichung | SHALLOW | OK | Lokal `server.json` an einem festgelegten Schema validiert; Paketidentität und Namespace abgeglichen; keine öffentliche Einreichung | Keine |
| Inspector, Verträge und Regression | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) umfasst jetzt 32 erforderliche SDK-Client-Szenarien und 37 erforderliche Fixture-Server-Szenarien, gespeicherte Wire-Aufzeichnungen und Negativkontrollen mit exakt erwarteten Fehlern für beide Rollen; [Folgeergebnisse](#conformance-follow-up-december-5) | Der kanonische Server behält 29 als `not implemented in lesson scope`gekennzeichnete Prüfungen; ein fehlerfreies Ergebnis der Fixture zertifiziert ihn nicht. Ein Upstream-Client-Mock ist ausdrücklich veraltet; sieben informative Szenarien werden von diesem Treiber nicht unterstützt. Inspector 2.17.0 bleibt UNVERIFIED |
| Skalierung, Serverless und Kosten/Latenz | SHALLOW | OK | [Lab mit zwei Replikaten](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separate Prozesse, gemeinsamer Speicher, wiederverwendetes Replikat, Latenz und korrelierte Traces (7 Tests) | Die ACA-Bereitstellung ist eine optionale Übung und wurde nicht ausgeführt (UNVERIFIED; kostenpflichtig) |
| Tool-Design und strukturierte Ergebnisse | SHALLOW | OK | [Tool-Design](../08-BestPractices/tool-design/README.md) (37 Tests): Array- und Skalar-Ausgaben, Schemafehler, begrenzte Komposition, nur lokal `$ref` | Die Tool-Auswahl des Modells verwendet einen deterministischen Stub, kein Live-Modell |
| Leerer Paginierungscursor | OK | OK | Leere und ausgelassene Cursor separat getestet in [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Keine |
| Sprachübergreifende Migration | INCONSISTENT | OK | Ein [gemeinsames Wire-Transkript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [Karten](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pro Sprache; [Kompetenzmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) mit [datierten Learn-Erfassungen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) und einer erwartungsgemäß nicht unterstützten modernen Prüfung | Go und Ruby sind nur Referenzhinweise; gehostete Foundry-Revisionen bleiben UNVERIFIED |
| Leitlinien für Mitwirkende und Aktualität der Nachweise | OUTDATED | OK | [AGENTS.md](../AGENTS.md) verwendet 00–12, die C-# Zeile 2.4.1 und eine ausdrückliche Ablösungsregel | Keine |

## Abdeckung der normativen Checkliste

| Checklistenpunkt | Lektion | Test | Ergebnis |
| --- | --- | --- | --- |
| M1 Keine Sitzungen; Handles sind keine Autorisierung | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sicherheit](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (Aufrufer B wird der Handle von Aufrufer A verweigert); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Getestet |
| M2 Keine Initialisierung; pro Anfrage `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [erster Server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Getestet |
| M3 `server/discover`; Regeln für stdio-Prüfungen | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) und Ports | Getestet |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Getestet (Python) |
| M5 Kein `ping`/`logging/setLevel`; pro Anfrage `logLevel` | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Getestet |
| M6 Tasks mit Opt-in; Abruf von/Aktualisierung/Abbruch | [Tasks-Lab](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Getestet |
| M7 MRTR `input_required`, neue ID, undurchsichtiger gebundener Zustand | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Getestet |
| M8 `resultType`; Unbekanntes wird abgewiesen; Fehlendes gilt nur für ältere Peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Getestet |
| M9 Keine SSE-Fortsetzung; neue ID; Replay-Sicherheit auf Anwendungsebene | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [Sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Getestet |
| m1 Aushandlung von Erweiterungen | [Tasks-Lab](../05-AdvancedTopics/mcp-tasks/README.md), [Beta-Übung](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Getestet |
| m2 W3C-Trace-Schlüssel in `_meta` | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [zwei Replikaten](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Getestet |
| m3 Deterministische `tools/list` Reihenfolge | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Getestet |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; keine Anmeldedaten | [Gateway-Lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Getestet |
| m5 `ttlMs`/`cacheScope`; private Caches; TTL ist kein Abrufintervall | [Caching-Lab](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Getestet |
| m6 Fehlende Ressource `-32602`; alte akzeptieren `-32002` | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` getestet; Akzeptieren von `-32002` wird vermittelt (keine Fixture für einen alten Ressourcenserver) |
| m7 RFC 9207 `iss` | [Sicherheit](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; Enterprise-Tests | Getestet |
| m8 DCR `application_type` | [Sicherheit](../02-Security/README.md), [Enterprise-Transkript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-Test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getestet |
| m9 Anmeldedaten nach Aussteller indiziert | [Sicherheit](../02-Security/README.md) | `flow.test.ts`; Enterprise-Tests mit Python und TypeScript | Getestet |
| m10 JSON Schema 2020-12; beliebiger JSON-Wert; kein Netzwerk `$ref`; begrenzte Komposition | [Tool-Design](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); Tests für Ausgabeschemas 3.20 | Getestet |
| m11 Nein `elicitation/complete`; URL-Modus für sensible Eingaben | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Getestet |
| m12 Fehlerzuweisung | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` Gateway, `-32021` Tasks, `-32022` 3.17 | Getestet; „niemals ausgeben `-32002` oder `-32042`“ wird gelehrt |
| D1 Roots, Sampling, Protokoll-Logging | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ersatz getestet: explizite Ablehnung des Handles in `test_advanced.py`; pro Anfrage `logLevel` in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Ersatz getestet; das Zulässigkeitsdatum 2027-07-28 wird gelehrt, nicht als Zusage zur Entfernung |
| D2 Altes HTTP+SSE | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Altes einfaches `404` in `05-AdvancedTopics/tests/conftest.py` | Getestet |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Keine | Gelehrt: keine aktuelle Sampling-Beispielsendung |
| D4 DCR nur aus Kompatibilitätsgründen | [Sicherheit](../02-Security/README.md) | DCR-Fallback-Test beibehalten | Getestet |
| PR 2710 numerische Grenzen | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Keine | Gelehrt: eine Korrektur des Schemagenerators ohne Laufzeit-Auswirkungen |
| SEP-2596 Lebenszyklus, SEP-1850 Prozess | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Keine | Als Prozess gelehrt, nicht als RPCs |
| SEP-2207 Aktualisierungstokens | [Wahlfach für Unternehmen](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test für abgelehnte Aktualisierungstokens | Getestet |
| SEP-2350 Anhäufung von Berechtigungsbereichen | [Gateway-Labor](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Step-up-Tests | Getestet |
| SEP-2351 Reihenfolge der AS-Metadaten | [Wahlfach für Unternehmen](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test mit pfadgebundenem Aussteller | Getestet |
| PR 2463 Liste = autorisierte Menge, darf leer sein | [Leitfaden vom 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [Caching-Labor](../04-PracticalImplementation/caching/README.md) | Wechsel des Aufrufers in `test_caching.py` | Gelehrt; Listen pro Aufrufer werden durchgespielt, eine leere autorisierte Liste nicht |
| Seitennummerierung: leerer Cursor, ein Berechtigungsbereich, Jitter/Backoff | [Seitennummerierung](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Getestet |
| Abbruch und HTTP-Framing | [Protokollfunktionen](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` leer) | Getestet |
| SSE-Keep-alives, `X-Accel-Buffering: no` | [Protokollfunktionen](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Getestet |
| stdio-Lebensdauer, Herunterfahren, Eindeutigkeit von Request-IDs | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [Echtzeit](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Tests zum Schließen von stdin; Request-ID-Test in [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Getestet |
| Keine Geheimnisse in Formularen; Roots setzen nichts durch; Vervollständigungen auf 100 begrenzt | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tests zu Geheimnissen in Frames in `test_url_mode.py` | Formulare getestet; die Obergrenze von 100 wird gelehrt (Kein Kursbeispiel implementiert Vervollständigungen) |
| SEP-2484 ist eine SEP-Voraussetzung | [Conformance-README](../.github/conformance/README.md) | Keine | Gelehrt |
| Erweiterung: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Vorhandenes Apps-Hostprojekt | Gelehrt mit Vergleich zu einem Host ohne Benutzeroberfläche |
| Erweiterung: EMA, Client Credentials (Stabil) | [Wahlfach für Unternehmen](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getestet (lokale Aussteller) |
| Erweiterung: Tasks (Beta) | [Tasks-Labor](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ist die Task-ID; Abbrechen ist nicht gleich Abschließen | Getestet |
| Erweiterung: Skills, Server Cards, Events (Beta) | [Vergleichsseite](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Getestet (Wahlfach) |
| Erweiterung: Experimentell | [Vergleichsseite](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Keine | Gelehrt: Revisionen fixieren, nur Wahlfächer |

## Zusammenfassung der Änderungen

| Kurzer Abschnitt | Element | Was geändert wurde | Dateien | Tests | Ergebnis |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lücke 1: privates Caching | Cache-Client mit zwei Prinzipalen; eine `listChanged` Invalidierung; MRTR wird nie gecacht | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Bestanden |
| §1, §6.2 | Lücke 2: lauschen und Wiederherstellung | Lektion 3.19 mit zwei aufgezeichneten Streams, erneutem Lauschen und einem Operationsschlüssel | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Bestanden |
| §1, §6.3 | Lücke 3: dauerhafte Tasks | Tasks-Labor in Python und C# (Tasks-Paket 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Bestanden |
| §1, §6.5 | Lücke 4: Gateway | `x-mcp-header` Spiegelung, authentifizierte Richtlinie, Step-up und W3C-Trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Bestanden |
| §1, §6.7 | Lücke 5: Migrations-Gate | Lektion 3.20 mit fixierten Peers in fünf Sprachen | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Bestanden |
| §2 | SDK-Migrationskarten | TypeScript-, Python- und C-#Karten für Rust und Java; Go-/Ruby-Referenzhinweis; Hinweise zu Stufen und Werkzeugen | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Lektion-3.20-Testsammlungen | Bestanden |
| §2, §4 | C# 2.4.1 | Pins nach Regressionstests von 2.4.0 aktualisiert; Tasks-Paket hinzugefügt | `.csproj` Dateien unter den Modulen 03–05 | NuGet-Testsammlungen | Bestanden |
| §3 | Zeilen der Lückenmatrix | Alle 36 Zeilen jetzt OK, mit Hinweisen zu verbleibenden Punkten | Siehe [Lückenmatrix](#updated-gap-matrix) | Wie aufgeführt | Bestanden |
| §4 | Bereitschaftsprüfung 3.18 | Die Prüfung wartet auf eine echte Antwort; keine Assertion abgeschwächt | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Lauf in §10 | Bestanden |
| §4 | Java- und Rust-Parität | Java 3.17 nur mit Core/3.18-Fixtures und Java-3.20-Port für alte Peers; Rust 3.17 mit Discover-Auswahl | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- und Cargo-Testsammlungen | Bestanden |
| §4 | Hinweise zu gehosteten Diensten | Foundry-Seiten weisen darauf hin, dass die Revision eines gehosteten Endpunkts nicht bestätigt ist | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Keine (Fließtext) | Erledigt |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Alte Navigationsbezeichnungen entfernt, URLs beibehalten; Lebenszyklussätze neu formuliert | READMEs der Lektionen | Keine (Fließtext) | Erledigt |
| §5 | Echtzeit und Sidecars | „Später noch einmal fragen“, „Bescheid geben, wenn es sich ändert“, „mir sagen, wie es läuft“ nebeneinander, je ein Fehler-Trace | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Bestanden |
| §6.4 | Zustimmung im URL-Modus | Formular- oder URL-Modus, genaues Ziel, Zustimmung, kein Prefetch, erneuter Versuch für das Ergebnis | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Bestanden |
| §6.6 | Discover ist kein Vertrauensnachweis | Registry, Server Cards, `server/discover` und `tools/list` verglichen; lokal `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Bestanden |
| §6.8 | Wahlfach für Unternehmen | Benutzerdelegierung, M2M, EMA ID-JAG, drei Zielgruppen, Fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Bestanden |
| §6.9 | Zwei Replikate | Getrennte Prozesse, gemeinsamer Speicher, wiederverwendetes Replikat, Latenz und Traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Bestanden; ACA NICHT VERIFIZIERT |
| §3 | Tool-Design | Strukturierte Ergebnisse und Schemasicherheit | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Bestanden |
| §3 | Beta-Erweiterungen | Vergleich mit Kennzeichnung der Stufen und ein Events-Wahlfach | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Bestanden |
| §3, §7 | Conformance-Gate | Fixierte Client- und Server-Testsammlungen; Negativkontrollen; Streaming/Identität/Reparatur des Ursprungs im kanonischen Server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [Gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 Client-Szenarien, 37 Fixture-Server-Szenarien, beide Negativkontrollen und Gateway-Regressionstests | Fixture besteht sauber; das Lektionenbeispiel behält 29 explizit abgegrenzte Basisprüfungen bei |
| §7 Später | Datierte Remote-Beobachtungen | Eine abgelehnte Discovery-Prüfung im Juli und eine unabhängig ausgewählte Legacy-Verbindung aufgezeichnet, die 2025-06-18 aushandelte; keine Anmeldedaten oder Tool-Aufrufe | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Fünf `RemoteObservationTests` in der 25 Tests umfassenden Migrationssuite; nur lokale Peers und gespeicherte Frames | Bestanden; keine Behauptung zur Remote-Unterstützung im Juli |
| §8 | Abdeckung | Jedem Checklistenelement zugeordnet | Siehe [Abdeckung](#coverage-of-the-normative-checklist) | Wie aufgeführt | Erledigt |
| §0.7 | Hinweise für Mitwirkende | Umfang 00–12, datierte SDK-Tabelle, Ablösungsregel | [AGENTS.md](../AGENTS.md), [Änderungsprotokoll](../changelog.md) | Keine (Fließtext) | Erledigt |
| §10 | Korrektur der Sammlung | Einfaches `pytest` in Modul 05 führt nur die Modulsuite aus | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 bestanden | Bestanden |

## Roadmap: Definitionen für abgeschlossen

| Phase | Definition für abgeschlossen | Status |
| --- | --- | --- |
| Jetzt | Kein universeller Handshake und keine Behauptung zum ersten Aufruf im Lernpfad | Erfüllt: Inspector- und Client-Lektionen überarbeitet; gemeinsames Transkript sendet `tools/list` zuerst |
| Jetzt | Der Cache-Test schlägt fehl, wenn Schlüssel Prinzipale übergreifen | Erfüllt: `test_caching.py` Partitionierungs- und Aufruferwechseltests |
| Jetzt | CI nennt die genaue Upstream-Version, Revision und das Szenario; ein negatives Fixture lässt den Job fehlschlagen | Erfüllt: `conformance.yml` fixiert Version, Revision und Anforderungssatz; `broken_server.py` schlägt fehl `sep-2575`. [GitHub-Actions-Nachweis](#observed-github-actions) bei der angegebenen Revision |
| Jetzt | .NET-Patch ausgewertet | Erfüllt: 2.4.1 geprüft und Pins aktualisiert |
| Als Nächstes | Zwei separate Datenströme erfasst | Erfüllt: 3.19-Wire-Recorder |
| Als Nächstes | Eine Task übersteht einen Client-Neustart; Tasks bleiben ohne Opt-in ungenutzt | Erfüllt: `test_tasks.py` |
| Als Nächstes | Header-/Body-Konsistenz und Identität verifiziert | Erfüllt: Gateway-Tests |
| Als Nächstes | Kein Test benötigt Produktionszugangsdaten | Nur lokale Aussteller, Loopback-Peers und eingefrorene Daten |
| Später | Kompatibilitätsmatrix mit Nachweisen oder einem Grund für UNVERIFIED in jeder Zelle | Erfüllt: [Kompatibilitätsmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Später | Datierte Remote-Beobachtungen | Für den öffentlichen Learn-Endpunkt erfüllt: [UTC-datierte Frames und Reproduktion](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) trennen den erwartungsgemäß nicht unterstützten Juli-Probeversuch vom Katalog vom 2025-06-18. Foundry- und interaktive Hosts bleiben UNVERIFIED |
| Später | Beta-Erweiterungen und das Ziel für März 2027 nach der Veröffentlichung erneut prüfen | Zurückgestellt, bis eine stabile Revision mit Tag vorliegt, wie im Brief gefordert |

### Abgleich der Abnahme der Implementierung

Das Server-Smoke-Gate der Phase „Jetzt“ war nicht die gesamte Empfehlung aus §3. Die
Nachbereitung umfasst den szenariobewussten SDK-Client, alle 32 erforderlichen Client-
Szenarien, einen separaten Client-CI-Job und gespeicherte Ergebnisse. Die
[Konformitätseinschränkungen](../.github/conformance/README.md#read-the-results-with-care)
trennen weiterhin die vollständige Fixture-Abdeckung vom kanonischen Basket-Server sowie
nicht unterstützte informative Szenarien von erforderlichen Fehlerfällen.

Zuvor offene Implementierungspunkte wurden anhand ihrer Commits
und Ausführungsnachweise abgeglichen. Das Übersetzungs-Tracking ist auf Wunsch des Nutzers ausgeschlossen,
da Übersetzungen automatisch generiert werden.

## Offene Entscheidungen und Standardwerte

Maintainer sollten diese Standardwerte bestätigen.

1. **Erforderliches Interoperabilitäts-Gate:** Python plus TypeScript. Das kanonische
   Konformitätsziel ist der Python-Server aus Lektion 3.17.
2. **Garantierte Erweiterungen:** Apps (Stable) und Tasks (Beta). Alles andere ist
   optional.
3. **Bezahltes Cloud-Deployment:** optionale Wahlaufgabe, kein bewertetes Ergebnis.
4. **Keine Zusage für jede Zelle:** Die Erweiterungsbeschränkungen von Java, die beiden gehosteten
   Einschränkungen und das fehlende Go-Modul sind in der Kompatibilitätsmatrix angegeben.
5. **Konformitäts-Pin:** Im Brief wurde v0.1.16 genannt, das vor dem Juli-
   Anforderungssatz liegt. Das Gate pinnt auf `0.2.0-alpha.12` auf `c37eec8` mit
   `--requirements 2026-07-28`. Ersetze es durch die erste stabile Version, die
   den Juli-Anforderungssatz enthält.

### Hinweise für Maintainer

- TypeScript, C# und Rust `Auto` greifen zurück auf `initialize` nach einem stdio
  `-32010`. Die Labs schützen vor diesem Downgrade; diese Schutzmaßnahme ist eine Übung und keine
  Spezifikationsregel. Bisher wurde kein Upstream-Issue erstellt.
- Der interne npm-Proxy taucht in den `resolved` URLs einiger Lockfiles auf.
- Aspire- und Foundry-Beispiele ziehen weiterhin ältere MCP-Pakete transitiv ein.
- `openai==3.61.0` (Ein Upstream-Dependabot-Pin) war nicht im
  Mirror des Build-Rechners verfügbar; der CI-Installationsvorgang von Modul 05 ließ sich lokal nicht reproduzieren.
- markdownlint (Standardregeln) zeigt im Vergleich zum Basis-Commit keine neuen Regelverstöße
  außer bei der Zeilenlänge (MD013, dem bestehenden Basiswert,) und einem MD034 in
  `08-BestPractices/tool-design/README.md`. Diese unformatierte E-Mail-Adresse ist absichtlich so belassen:
  `test_lesson_readme_lists_every_fixture_request` prüft, dass die README
  jede Fixture-Anfrage wortgetreu enthält.

## Nicht verifizierte Punkte

| Punkt | Grund |
| --- | --- |
| Lokale Windows-Ausführungen mit Python 3.13.17 | Lokal war nur 3.13.14 verfügbar; der beobachtete Linux-Workflow ist für 3.13.17 konfiguriert |
| Wiederherstellungen von öffentlichem npm und PyPI | Die Wiederherstellungen verwendeten einen internen Mirror |
| Informative Client-Gate-Szenarien | Sieben nicht implementierte Erweiterungs-/Fälle nach der Veröffentlichung bleiben als nicht unterstützt erhalten und werden für Juli nicht bewertet. Die erforderlichen Szenarien werden ausgeführt |
| Inspector 2.17.0 | Erfordert eine interaktive Browser-Sitzung |
| APIM-Richtlinie | Nicht angewendet; würde ein kostenpflichtiges Gateway erfordern |
| ACA-Deployment mit zwei Replikaten | Optionale kostenpflichtige Wahlaufgabe |
| Echtes Entra oder Okta, SAML, PKCE-Browser-Flow | Absichtlich nur lokale Aussteller |
| Lokale Rust-Beispiele für Windows, die einen C-Compiler benötigen | Auf dem lokalen Rechner ist kein Compiler vorhanden; die zugehörigen Beispiel-CI-Jobs liefen unter Linux mit der angegebenen Revision erfolgreich |
| Host-Integration des Moduls 10 mit AI Toolkit | Der Offline-Beispiel-CI-Job wurde erfolgreich ausgeführt; damit wird jedoch nicht der echte AI-Toolkit-Host getestet |
| Gehostete Foundry-Revisionen und Interoperabilität mit interaktiven Hosts | Die datierte Remote-Beobachtung umfasst nur den öffentlichen Learn-Endpunkt und den Python-SDK-Client; es wurden weder ein Tenant-Endpunkt noch echte Zugangsdaten, Inspector oder VS Code verwendet |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` von einem echten Peer | Die Testsuite verwendet das SDK direkt; kein eingefrorener Peer sendet diese Fehler, daher deckt ein Stub-Transport sie ab |
| Tasks-Spezifikation über `ext-tasks@cc9aaac` | Die Beta-Erweiterung kann sich ändern |
| TypeScript- oder Rust-Tasks; Rust 3.18; Nicht-Python-Abonnements | Außerhalb der im Brief geforderten Sprachen |

## Nachbereitung der Übersetzungen

Auf Wunsch des Nutzers ausgeschlossen: Übersetzungen werden automatisch generiert.
Es wurden keine übersetzten Dateien oder Übersetzungskonfigurationen geändert.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->