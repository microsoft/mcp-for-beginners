# Fähigkeitsmatrix: Was jede Sprache nachweist

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese Seite zeigt, welche MCP- `2026-07-28` Verhaltensweisen dieser Kurs in jeder
Sprache nachweist und wie. Jede Zelle ist eine der folgenden:

- **Getestet**: ein Test in der Beispiel-CI prüft das Verhalten und schlägt aus dem
  richtigen Grund fehl. Die Zelle nennt den Test.
- **Erwartungsgemäß nicht unterstützt**: das festgelegte SDK bietet die Funktion nicht. Das ist eine
  bekannte Einschränkung, kein Fehler.
- **Nicht implementiert**: für dieses Paar gibt es im Kurs kein Beispiel. Die Zelle nennt den
  Grund.
- **NICHT VERIFIZIERT**: es gibt ein Beispiel oder Snippet, aber kein Test in diesem Repository
  führt das Verhalten aus. Die Zelle nennt den Grund.

Go ist nur eine Referenzspalte. Der Kurs hat keinen Go-Lernpfad, daher wird keine Go-Zelle
bewertet. Siehe die [Referenzhinweise zu Go und Ruby](cards/reference-go-ruby.md).

Zuletzt geprüft am 2026-12-05 anhand der in [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 mit Node-Adapter 2.1.2, C# 2.4.1, Java
2.2.0 und Rust `rmcp` 3.12.1. Alle Zellen mit „Getestet“ bestanden einen lokalen Beispiel-CI-
Lauf am 2026-12-04 und 2026-12-05.

> [!IMPORTANT]
> Diese Matrix garantiert nicht jede Zelle. Die moderne API von Java 2.2.0 unterstützt keine Tasks,
> zwei gehostete Foundry-Endpunkte bestätigen keine Wire-Revision, und der
> Kurs hat kein Go-Modul. Diese Seite nur anhand einer getaggten stabilen
> MCP-Revision neu festlegen.

## Kernprotokoll

| Verhalten | Python | TypeScript | C# | Java | Rust | Go (Referenz) |
| --- | --- | --- | --- | --- | --- | --- |
| Gemeinsames neunstufiges Wire-Transkript: Discovery, `_meta`, `-32022`, `tools/list` als erste moderne Anfrage, Identität optional | Getestet: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) gegen `solution/python` | Getestet: `npm test` läuft `test_transcript.py` gegen `solution/typescript` | Getestet: `test_transcript.py` gegen `solution/dotnet` | Getestet: `test_transcript.py` gegen `solution/java` | Getestet: `test_transcript.py` gegen `solution/rust` | Nur Referenz |
| Zustandslose Handles, die über Replikate hinweg an den Aufrufer gebunden sind (M1) | Getestet: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Getestet: dasselbe Skript über `npm test` | Getestet: dasselbe Skript gegen `solution/dotnet` | Getestet: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Getestet: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Nur Referenz |
| Versionsprüfung pro Anfrage über stdio (M2) | Getestet: `17 test_protocol.py` | Getestet, mit gekennzeichneter Behelfslösung: SDK 2.4.0 `serveStdio` prüft nur die erste Anfrage. Siehe die [TypeScript-Karte](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Getestet: `17 test_protocol.py` | Getestet: `17 test_protocol.py` | Getestet: `17 test_protocol.py` | Nur Referenz |
| Das SDK-Clientprogramm pinnt die Revision (`ProtocolVersion`, nullable strukturierte Ausgabe, annotierter Inhalt) | Getestet: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Getestet: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Getestet: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NICHT VERIFIZIERT: Die Java-Karte zeigt den modernen Client, aber nur für den Server und den URL-Client gibt es Tests | Getestet: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Nur Referenz |
| Fallback für veraltete Peers, Schutz vor stillem Downgrade, nicht unterstützt versus fehlgeschlagen (Lektion 3.20) | Getestet: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 Tests einschließlich datierter Prüfungen für Remote-Evidenz | Getestet: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` Fälle, einschließlich eines Berechtigungsfehlers, der niemals zu einem Downgrade führt, und eines ungültigen `structuredContent` | Getestet: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 Prüfungen; das SDK führt bei einem stdio- `-32010` Probe-Fehler ein Fallback aus, daher lehnt der Lab-Wrapper es ab | Getestet: [`solution/java`](solution/java/README.md), 19 JUnit-Tests für die moderne API von SDK 2.2.0; kein automatisches Fallback, daher ist das Downgrade eine explizite Option und ein strikter Client schlägt mit deutlichem Fehler fehl | Getestet: [`solution/rust`](solution/rust/README.md), 13 `cargo test` Fälle; `Discover` lehnt ab `-32010`, `Auto` führt ein Fallback aus | Nur Referenz |
| Upstream-Konformität, `0.2.0-alpha.12` bei `c37eec8` | Getestet: 32 erforderliche SDK-Client-Szenarien und negative Kontrollfälle für beide Rollen in [`conformance.yml`](../../../../.github/workflows/conformance.yml). Das Referenz-Fixture besteht 37/37 erforderliche Serverszenarien ohne Baseline; dies zertifiziert nicht den kanonischen Basket-Server, der 29 als `not implemented in lesson scope`. [Ein Mock im Client-Test-Harness ist ausdrücklich Legacy](../../.github/conformance/README.md#sdk-client-and-negative-client) | Nicht implementiert: absichtlich nur eine kanonische Sprache | Nicht implementiert: absichtlich nur eine kanonische Sprache | Nicht implementiert: absichtlich nur eine kanonische Sprache | Nicht implementiert: absichtlich nur eine kanonische Sprache | Nur Referenz |

## Interaktionsmuster

| Verhalten | Python | TypeScript | C# | Java | Rust | Go (Referenz) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, neue Anfrage-ID, opaker gebundener Zustand (M7) | Getestet: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Getestet: `npm test` läuft `18 test_protocol.py` | Getestet: `18 test_protocol.py` gegen `solution/dotnet` | Nicht implementiert: Das Java-Beispiel 3.18 ist nur ein Client im URL-Modus | Nicht implementiert: kein Rust-3.18-Beispiel; die [Rust-Karte](cards/rust.md) nennt die MRTR-fähigen Antworttypen | Nur Referenz |
| Unbekannt `resultType` abgelehnt; bei früheren Peers bedeutet „nicht vorhanden“ vollständigen Abschluss (M8) | Getestet: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Nicht implementiert | Nicht implementiert | Getestet: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) schreibt eine um `resultType` | Nicht implementiert | Nur Referenz |
| Elicitation im URL-Modus: genaues Ziel, Einwilligung, kein Prefetch, Wiederholung für das Ergebnis (m11) | Getestet: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Nicht implementiert | Nicht implementiert | Getestet (Client-Parität): `UrlClientTest` und `parity_check.py` | Nicht implementiert | Nur Referenz |
| `subscriptions/listen`: Ack, Filter, erneutes Abonnieren, keine Wiedergabe; Fortschritt im Aufruf-Stream (M4, M9) | Getestet: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nicht implementiert: Die Kurzbeschreibung verlangt TS oder Python | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| Privater Cache über Autorisierungskontexte hinweg; `listChanged` wird einmal ungültig (m5) | Getestet: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Getestet: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |

## Erweiterungen

| Verhalten | Python | TypeScript | C# | Java | Rust | Go (Referenz) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) mit Text-Fallback | Nicht implementiert | Getestet: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| Tasks (Beta): optional, Abruf, `tasks/update`, Abbruch, Bindung an den Aufrufer, Neustart (M6) | Getestet: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Nicht implementiert | Getestet: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) mit `ModelContextProtocol.Extensions.Tasks` | Erwartungsgemäß nicht unterstützt: Die moderne API des Java-SDK 2.2.0 unterstützt keine Tasks | Nicht implementiert | Nur Referenz |
| Erweiterungsaushandlung mit und ohne Erweiterung (m1) | Getestet: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Nicht implementiert | Getestet: `SelfTest.cs` | Erwartungsgemäß nicht unterstützt: Keine Java-Erweiterung prüft | Nicht implementiert | Nur Referenz |
| Ereignisse (Beta) optional | Getestet: `test_events.py` | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| Enterprise-verwaltete Autorisierung und Client-Anmeldedaten (Stabil) | Getestet: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getestet: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), nur Kernvertrag | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |

## Transport, Gateway und Autorisierung

| Verhalten | Python | TypeScript | C# | Java | Rust | Go (Referenz) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` dem Body entsprechen; `400` mit `-32020` (m4) | Getestet: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Getestet: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| Weitergereichte Header autorisieren nie; Bereichsverweigerung und Step-up | Getestet: `test_gateway.py` | Getestet: `gateway.test.ts` | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| W3C-Trace-Kontext über den Hop hinweg (m2) | Getestet: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Getestet: `gateway.test.ts` | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| RFC 9207 `iss` Prüfung vor der Tokenanfrage (m7) | Getestet: `test_gateway.py` Step-up-Tests; `test_enterprise_auth.py` | Getestet: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |
| CIMD zuerst, DCR als Kompatibilitäts-Fallback (D4, m8) | Getestet: `test_enterprise_auth.py` Registrierungstests | Getestet: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Nicht implementiert | Nicht implementiert | Nicht implementiert | Nur Referenz |

## Remote-Beobachtungen

Am **2026-12-05 um 01:47 UTC**, Python `mcp==2.3.0` wurde der öffentliche Microsoft
Learn-Endpunkt beobachtet. Die [datierten Mitschnitte und die Reproduktion](remote-observations/README.md)
unterscheiden eine fehlgeschlagene moderne Probe von einer ausdrücklich ausgewählten Legacy-Verbindung.

| Remote-Verhalten | Nachweis und Status |
| --- | --- |
| Juli `server/discover` | Als nicht unterstützt beobachtet: HTTP 200 enthielt `-32601`. Der strikte Client lehnte ein Downgrade ab; Unterstützung im Juli wurde nicht nachgewiesen. |
| Legacy-Initialisierung und Katalogauflistung | Beobachtet: Eine separate Verbindung handelte **2025-06-18** aus und listete drei öffentliche Tools auf. Es wurde kein Tool aufgerufen. |
| Autorisierung, Abonnements, Erweiterungen und Toolausführung | NICHT VERIFIZIERT: nur Metadaten; angekündigte Funktionen wurden nicht geprüft. |
| Gehostete Foundry-Toolbox-Endpunkte | NICHT VERIFIZIERT: Es wurden weder Projektendpunkt noch Anmeldedaten verwendet. [3.16](../16-foundry-toolbox/README.md) und [5.x Foundry-Toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) behalten ihre Vorbehalte bei; ihre Clients verwenden in der CI lokale Fixtures. |
| Inspector, VS Code und andere interaktive Hosts | Durch diese Beobachtung NICHT VERIFIZIERT: Sie verwendet den Python-SDK-Client, nicht diese Hosts. |

Die lokalen `RemoteObservationTests` prüfen diese Mitschnitte, ohne Kontakt aufzunehmen
Microsoft Learn, einschließlich einer negativen Aussage, die auch nicht belegt, dass es im Juli
Unterstützung gibt. Ein gehosteter Endpunkt kann sich unabhängig von seinem SDK oder diesen
Snapshots; machen Sie aus einer Beobachtung keine Protokollgarantie.

## So aktualisieren Sie diese Seite

1. Fügen Sie eine Zelle nur hinzu oder ändern Sie sie auf Grundlage eines Tests, der in der CI für Beispiele ausgeführt wird, oder einer angegebenen
   UNVERIFIED-Begründung.
2. Notieren Sie das Datum und die von Ihnen geprüften SDK-Pins.
3. Wenn ein SDK ein Feature hinzufügt, das als **voraussichtlich nicht unterstützt galt**, ändern Sie die Zelle
   erst nachdem ein Test bestanden wurde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->