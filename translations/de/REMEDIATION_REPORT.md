<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Bericht zur Behebung der MCP-Lehrplanmängel

## Ergebnis und Umfang

**Status aktualisiert am 3. Dezember 2026, basierend auf `main` unter
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Die unten beschriebenen Migrations-PRs
(#1277 bis #1302) und die PRs für die Einsteiger-Journey (#1318 bis #1332) sind
in `main` zusammengeführt; zum Zeitpunkt dieser Statusprüfung waren keine weiteren PRs offen. Beispiele aus dem eigenen Projekt
zielen auf MCP `2026-07-28` ab, mit nativen Nachweisen zur Offline-Ausführung für die
unten aufgeführten Bereiche. Dies ist **weder eine Sicherheitsfreigabe noch eine Zertifizierung für jedes
SDK, jede Bereitstellung, externe Integration oder Dokumentations-Snippet**.

Das ursprüngliche Audit begann bei `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Die
kombinierte Quellvalidierungsrevision ist
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Die Nachweise pro Modul weiter unten wurden
anhand dieser Revisionen vor dem Zusammenführen erfasst und sind **historisch**; die aktuellen
gehosteten Nachweise finden sich unter [CI, Aktualisierungsabdeckung und
Reproduktion](#ci-update-coverage-and-reproduction). Dieser Bericht ersetzt die
Angaben zum Migrationsstatus im datierten [historischen Audit](AUDIT_REPORT.md); er
ändert nicht die ursprünglichen Ergebnisse dieses Audits.

Die Module **00 bis 12** sind abgedeckt. Die generierten Dateien `translations/` und
`translated_images/` wurden weder bearbeitet noch als Programme aus dem eigenen Projekt gezählt.
Unverarbeitete authentifizierte Sicherheitsexporte, das vollständige Alarmregister, Sicherheitsnachweise zum Quellcode
und detaillierte Befehlsprotokolle verbleiben in eingeschränkten Sitzungsartefakten und nicht in
diesem öffentlichen Repository.

## Offizielle Baseline

Offizielle Veröffentlichungs- und Spezifikationsquellen wurden am 2.–3. Dezember 2026 überprüft. Die
vollständige Versionshistorie der Spezifikation enthielt keine neuere stabile Revision und
keinen neueren RC. `2026-07-28-RC` ist nicht die endgültige Revision.

| Komponente                            | Beobachtetes Ziel                                          | Offizielle Nachweise                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, endgültig                                      | [Spezifikation][spec], [Veröffentlichung][spec-release], [Änderungsprotokoll][spec-changelog]                |
| Python-SDK                           | `mcp==2.3.0`                                             | [Veröffentlichung][python-release]                                                                  |
| TypeScript-SDK                       | Modularer Client/Server/Kern `2.4.0`; Node-Adapter `2.1.2` | [Veröffentlichung][typescript-release]                                                              |
| Legacy-Monolithpaket für TypeScript | `@modelcontextprotocol/sdk` Veröffentlichung `1.32.2`             | [Veröffentlichung][legacy-typescript-release]; kein monolithisches SDK `2.4.0`                         |
| C#-SDK                               | `ModelContextProtocol` `2.4.0`                           | [Veröffentlichung][csharp-release]                                                                  |
| Java-SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust-SDK                             | `rmcp` `3.12.1`                                          | [Veröffentlichung][rust-release]                                                                    |
| Go                                   | Nicht zutreffend                                           | Keine erfassten Go-Quellen oder `go.mod` im Umfang                                                  |
| MCP Inspector                        | Offizielle Quellcodeveröffentlichung `2.17.0`                         | [Veröffentlichung][inspector-release]; Quellcodeausführung, keine erfolgreiche Installation des npm-Artefakts |
| Sicherheit / Autorisierung             | Revision `2026-07-28`                                    | [Sicherheitshinweise][security-spec], [Autorisierung][authorization-spec]                    |

Getestete Toolchains waren Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
Laufzeit `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16` und Rust `1.100.1`.
Dies sind **getestete Versionen** und kein Nachweis dafür, dass jede deklarierte Mindestruntime
funktioniert. Tools und Umgebungen waren isoliert; es wurden keine globalen Runtimes, Anmeldedaten,
Sicherheitseinstellungen oder Zertifikatsprüfungen geändert.

## Historischer Snapshot der Sicherheitsmeldungen und lokale Anwendbarkeit

> **Historischer Snapshot, kein aktueller Meldungsstatus.** Alles in diesem Abschnitt
> wurde am 3. Dezember 2026 zwischen etwa 02:00 und 02:32 UTC erfasst, bevor die
> Migrations-PRs zusammengeführt wurden. Der aktuelle Meldungsstatus wurde für diesen
> Bericht nicht erneut abgefragt und wird hier nicht behauptet. Die zusammengeführten Änderungen belegen nicht,
> dass irgendeine GitHub-Meldung geschlossen ist. Ein autorisierter Maintainer sollte den Tab „Security“
> prüfen und die paginierten Abfragen erneut ausführen (siehe [verbleibende Aufgaben für
> Betreiber](#documentation-and-remaining-operator-work)).

Die abschließende paginierte API-Abfrage am **3. Dezember 2026, ungefähr 02:00
UTC**, gab zunächst dieselben **185 Datensatz-IDs** zurück wie die ursprüngliche
Abfrage. Alle Seiten wurden erfasst. Wichtig ist, dass der mit
`state=open` abgefragte Endpunkt **einen Datensatz enthielt, der bereits am 23. Oktober als behoben markiert war**. Eine
unabhängige Wiederholungsabfrage bestätigte diese Abweichung. Die Zählung der tatsächlichen Datensatz-
status ergab **184 offene Meldungen**, nicht 185. Der historische Export wurde beibehalten,
ohne den behobenen Datensatz stillschweigend zu löschen. Eine abschließende Abfrage um **02:32 UTC**
gab **182 offene Datensätze plus den bereits behobenen Datensatz** zurück. Direkte einzelne
API-Abfragen bestätigten, dass die beiden anderen veralteten kritischen Baseline-Datensätze um 02:28 UTC
behoben wurden. Den Migrations-PRs wird keine Schließung zugeschrieben, da sie zu diesem Zeitpunkt noch
nicht zusammengeführt waren.

| Schweregrad  | Zuvor offen | Abschließend offen | Neu außerhalb des ursprünglichen Bereichs lokal | Während des Audits als behoben markiert, obwohl bereits in der Baseline | Noch innerhalb des ursprünglichen Bereichs lokal |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritisch  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Hoch      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Mittel    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Niedrig       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Gesamt** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Dies sind **Anzahlen von Alarminstanzen**, keine eindeutigen Hinweise oder nachgewiesenen Exploit-
pfade. Beim Abgleich wurde der für jeden Hinweis angegebene Bereich mit den ursprünglichen
und den eingecheckten Integrations-Lockdateien verglichen:

- **75** Instanzen enthalten weiterhin Pakete außerhalb ihrer ursprünglichen Bereiche.
- **98** Instanzen enthalten Pakete, die in neu generierten Abhängigkeitsbäumen fehlen.
- **9** Instanzen betreffen entfernte, veraltete gebündelte Abhängigkeitsmanifeste.
- **2 anfänglich offene Datensätze** waren bereits in der Baseline unauffällig und wurden
  während des Snapshots von GitHub als behoben markiert.
- **1 weiterer behobener Datensatz** war ebenfalls bereits in der Baseline unauffällig.

Das Fehlen ist kein Testergebnis: Nachweise zu Ersatzprogrammen sind
separat erfasst. Ein lokaler Bereichsabgleich ist weder eine erneute vollständige Prüfung aller Hinweise noch eine Meldungs-
verworfung oder Schließung durch GitHub. Die Anzahl der Push-Banner stimmte mit den jeweiligen
tatsächlichen offenen Statusangaben überein, nicht mit den ungefilterten Anzahlen der zurückgegebenen Zeilen.

| Quelle oder Einstellung                  | Beobachtetes Ergebnis (Snapshot)                   | Verbleibende Maßnahme                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Offene / verworfene Dependabot-Meldungen        | `182` / `0`; ein zusätzlicher behobener Datensatz wurde zurückgegeben | Die paginierte Abfrage erneut ausführen und die Statusangaben prüfen, nachdem die PRs zusammengeführt wurden                  |
| Offene Code-Scanning-Meldungen          | `0`                                          | Aus einer leeren Liste nicht auf eine vollständige Scannerkonfiguration schließen                            |
| Repository-Sicherheitshinweise              | `0`                                          | Kein Nachweis für das Fehlen nicht offengelegter Mängel                                               |
| Meldungen des Secret-Scannings             | **NICHT VERIFIZIERT**, HTTP `404`                   | Administrator muss zwischen nicht verfügbarem Zugriff und deaktiviertem Scanning unterscheiden                  |
| Offene, von Dependabot erstellte PRs       | `0`                                          | Die Behebungs-PRs wurden manuell vorbereitet und nicht vom Bot erstellt                                   |
| CodeQL-Konfiguration für die Standardeinrichtung | **NICHT VERIFIZIERT**, HTTP `403`                   | Administrator muss die wirksamen Einstellungen prüfen                                             |
| Einstellungen für Sicherheitsupdates / Meldungen | **NICHT VERIFIZIERT**, HTTP `404`                   | Es wurden keine Einstellungen geändert                                                                  |
| Vertrauliche Meldung                | API gab `enabled: false` zurück                | Befolge [SECURITY.md](SECURITY.md) und MSRC; aktiviere ohne Genehmigung keine Alternative |

Das vertrauliche **Alarmregister mit 185 Einträgen** enthält alle 182 Datensätze, die zum
Snapshot noch offen waren, sowie die drei veralteten, bereits im Ausgangsbestand behobenen Datensätze. Es umfasst Quelle/ID,
GHSA/CVE, CVSS, Paket/Ökosystem, Manifest- und Ausgangsbestandszeilen, Beispiel, betroffenen
Bereich, erste gepatchte Version, Abhängigkeitsbeziehung, Bot-PR-Status, Alter in UTC,
Versionen im Ausgangsbestand/aktuelle Versionen, GitHub-Status, Fehlerbehebungsgruppe und Disposition. Fehlende API-
Daten sind ausdrücklich **NICHT VERIFIZIERT**. Die drei veralteten Einträge des Ausgangsbestands werden diesen
Änderungen nicht zugerechnet und wurden nicht verworfen. Dieser Arbeit wird keine live erfolgte Schließung
zugerechnet.

### Gruppen zur Behebung von Abhängigkeiten

Alle acht PRs unten wurden am 3. Dezember 2026 in `main` zusammengeführt.

| Umfang                    | Neu behobene ursprüngliche Instanzen | Sicherheits-PR | Aktuelle Migration |
| ------------------------- | -----------------------------------: | -------------- | ----------------- |
| Modul 02                  |                                   14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, einschließlich Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                  |                                    3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                  |                                    9 | [#1277][pr1277] | [#1290][pr1290]   |

Die vollständige Migration von Modul 04 (#1301) ersetzt die minimale Aktualisierung der
veralteten Abhängigkeit (#1282); beide wurden zusammengeführt. Die Instanzzahlen entsprechen dem Abgleich des ursprünglichen Bereichs,
der im obigen Snapshot aufgezeichnet ist, und sind keine aktuelle Anzahl von Warnmeldungen.

## Tracker für Migration und native Ausführung

Alle PRs in dieser Tabelle wurden in `main` zusammengeführt (3. Dezember 2026). Die lokalen
Nachweise wurden für den Quellstand jedes PRs vor dem Zusammenführen aufgezeichnet, nicht für `main`; der spätere
gehostete Lauf auf `main` wird unter [CI, Abdeckungsaktualisierung und
Reproduktion](#ci-update-coverage-and-reproduction) beschrieben. **BESTANDEN** bedeutet, dass die benannte
lokale Prüfung für den aufgezeichneten Quellstand bestanden wurde. Provider-Mocks testen die SDK-
Integration, ohne den Live-Zugriff auf Provider nachzuweisen. Gemeinsame Test-Suites und sich überschneidende
native/Inspector-Prüfungen dürfen nicht als unabhängige Anwendungszahlen
addiert werden.

| Modul | Aktion und Nachweise                                                                                                                                                                                                                   | Zusammengeführter PR | Ausdrückliche Einschränkung                                                                                                    |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Host-/Client-/Modellrollen, Discovery, MRTR, Föderation und Aussagen zur Datenkontrolle korrigiert; vier lokale Referenzen und gezielter Markdown-Lint bestanden                                                                       | [#1293][pr1293] | Drei Diagramme hinsichtlich der Quelle geprüft, nicht gerendert                                                               |
| 01     | Erfundenen/veralteten APIs für vier Sprachen ersetzt; C#/Java-Kompilierung, Python-/JS-Laden/Syntax bestanden; 36 begrenzte echte Wire-Austausche; abschließende JSON-Schema-Prüfungen bestanden                                      | [#1302][pr1302] | Inline-Beispiele separat getestet; vollständige Upstream-Konformität nicht zertifiziert                                       |
| 02     | Aktuelle OAuth-/Sicherheitslektionen und geschütztes offizielles SDK-Beispiel; saubere npm-Installation/Build, 21 Tests, separate geschützte Inspector-Liste/zwei Aufrufe                                                             | [#1284][pr1284] | Browser-/Provider-/CIMD-/Cloud-Integration und abschließende Aktualisierung der Hinweise noch nicht verifiziert                |
| 03     | Alle 14 npm-Wurzeln wiederhergestellt; 13 Builds plus JS-Syntax, sechs gezielte Test-Suites und 14 zentrale Protokollprüfungen; sieben .NET-Builds/Shared-Smoke-Test; sechs Java-Wurzeln/19 Tests; sechs native Rust-Gruppen; 46 Python-Prüfungen | [#1289][pr1289] | Ein Timeout beim Start eines Python-Unterprozesses; unveränderte vollständige Wiederholung bestanden; Live-Modelle/Identität/Editor/Bereitstellung nicht verifiziert |
| 04     | Vier echte JS-/TS-Protokolltests; fünf Python-/Paginierungstests und beide dokumentierten Clients; eigenständiger .NET- und Aspire-verwalteter HTTP-Smoke-Test; drei Java-Tests und saubere Verifizierung; acht Inspector-Operationen | [#1301][pr1301] | Abschlussdaten ausdrücklich simuliert; Cloud-Bereitstellung und abschließende Aktualisierung des npm-Audits nicht verifiziert     |
| 05     | Veraltete Backchannels durch explizite aktuelle Abläufe, vom Provider verantwortete Aufrufe und ausführbare Beispiele ersetzt; 31 Python-Prüfungen, vier Java-Tests, Offline-Prüfungen des Notebooks und fünf Inspector-Operationen | [#1285][pr1285] | Live-Azure/Foundry/Suche/Broker/Qualität und NVD-Scan nicht verifiziert                                                        |
| 06     | Nicht unterstützte Standardbibliotheks-/Beitrags-APIs durch einen begrenzten echten CSV-Server ersetzt; sechs Tests, dokumentierter Client und Inspector-Listen-/Filteraufruf bestanden                                               | [#1296][pr1296] | Kein URL-/Dateizugriff; Veröffentlichung und andere Plattformen nicht verifiziert                                             |
| 07     | Nicht unterstützte APIs/Statistiken/Compliance-Aussagen durch drei synthetische, quellenbasierte Szenarien ersetzt; neun Tests, Client und Inspector-Listen-/Aufruf zum Genauigkeitsverlust bestanden                                | [#1298][pr1298] | Keine Aussage zu klinischer Gültigkeit oder Live-EHR/Finanzen/Providern; Unterstützung für externe Serverrevisionen nicht verifiziert |
| 08     | Unvollständigen Pseudocode durch aktuelle Dokumentensuche und Client-Workflow ersetzt; sieben neue Tests, sechs beibehaltene SQLite-Sidecar-Tests und Inspector-Listen-/Suchaufruf bestanden                                           | [#1297][pr1297] | Sidecar ist ein gewöhnlicher Python-Helfer, kein MCP-Endpunkt                                                                |
| 09     | Chainlit/Semantic Kernel `mcp<2`-Blocker entfernt; aktueller lokaler stdio-/HTTP-Standard und begrenzte CLI für Studienpläne; 11 unittest-Prüfungen, Kompilierung und dokumentierte Befehle bestanden                     | [#1286][pr1286] | Öffentlicher Learn-Endpunkt lehnte moderne Discovery ab; optionale explizite Legacy-Interoperabilität ist davon getrennt      |
| 10     | Aktuelle SDK-Labs vereinheitlicht und veraltete gebündelte Inspector-Bäume entfernt; 17 Tests in hash-gesperrten pip- und eingefrorenen uv-Umgebungen; echte Listener, Chromium, temporäres Git und erfasster Editorstart; Nachweis per CLI und tatsächlicher Inspector-GUI | [#1290][pr1290] | Live-Inferenz, authentifizierte Toolkit-/Copilot-Benutzeroberfläche, externer Klon und tatsächliche Editor-GUI nicht verifiziert |
| 11     | Eine kanonische Datenbank-/RAG-App für die 13 Lektionen hinzugefügt; 39 Tests bestanden, ein Überspringen wegen Live-Datenbank; Regressionstest für tatsächliche Discovery und Inspector-Tool-Prüfungen                                    | [#1283][pr1283] | Live-PostgreSQL/RLS, Identität, Einbettungen, Bereitstellung und Last nicht verifiziert                                         |
| 12     | Tooling-Einrichtung und Kompatibilitäts-/Sicherheitsgrenzen korrigiert; lokale und externe Ziele bestanden; vorhandener Rechner und moderne Rohprüfungen bestanden                                                                    | [#1288][pr1288] | Schritte für aktuelle App-Benutzeroberfläche/OAuth/Cloud nicht ausgeführt                                                      |

Das eingeschränkte aktuelle Inventar ergänzt die ursprünglichen 77 Kandidatenwurzeln
um neu eingeführte gemeinsame Test-Suites und Ersatzbeispiele. Es erfasst
deklarierte Abhängigkeiten getrennt von getesteten Laufzeitumgebungen und beobachtetem Wire-
Verhalten. Dokumentarische Lektionen, aggregierte Wurzeln, Notebooks, Helfer, Clients und
entfernte Startpakete werden nicht als unabhängig laufende Server ausgewiesen.
Aktuelle SDK-Deklarationen und Lockfiles bleiben erhalten, um die Reproduzierbarkeit anhand
der aufgezeichneten nativen Nachweise zu ermöglichen, nicht als dauerhafte Kompatibilitätsgarantien. Die
alte `mcp<2`-Einschränkung des Standards von Modul 09 wurde entfernt. Keine beibehaltene Deklaration
verhindert eine Behebung der ursprünglichen Warnungsbereiche; diese Schlussfolgerung ersetzt
keine blockierten neuen Advisory-Scans. Das vertrauliche Inventar der Pin-Entscheidungen
unterscheidet tatsächliche SDK-Deklarationen von Treffern einer breiten Suche nach Projektnamen oder
Eigenschaften.

## Änderungen an Protokoll und Sicherheitshinweisen

| Anforderung             | Implementiert oder getestet                                                                                                           | Einschränkung                                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Zustandsloser Kern      | Echte Discovery; Anfrage `_meta`, Serveridentität, vollständige Ergebnisse; kein Legacy-Handshake/Sitzungsheader in den getesteten modernen Pfaden | Keine erschöpfende Upstream-SDK-Konformitätssuite                                                            |
| Transport               | Native stdio- und Streamable-HTTP-Clients/Server; moderne HTTP-Routing-/Ergebnisprüfungen                                            | Produktions-Proxy, Browser, Bereitstellung und Herkunftsrichtlinien müssen umgebungsspezifisch validiert werden |
| MRTR                    | Tatsächliche, vom Client verantwortete Eingabeauflösung/Provider-Integration, typisierte Antworten und geschützter Zustand in geeigneten Beispielen | Integrität bedeutet weder einmaligen Verbrauch noch Idempotenz von Effekten; eine exakt autorisierte Wiederholung kann einen Effekt erneut auslösen |
| Nachweis der Discovery      | Python-Clients senden Discovery explizit, validieren `DiscoverResult`und übernehmen es anschließend                                                   | Der erzwungene Modus `discover()` allein kann synthetische zwischengespeicherte Daten zurückgeben und ist kein Nachweis auf Protokollebene                       |
| Ergebnis/Cache-Verhalten   | Rohdatenprüfungen decken `resultType`, Cache-Felder, Serveridentität, deterministische Auflistung und ungültige/fehlende Eingaben in benannten Testsuiten ab       | Die Inspector-Normalisierung ist kein Nachweis für jedes Rohdatenfeld                                                 |
| Paginierung              | Unveränderlicher Katalog mit 12 Ressourcen, Seiten mit vier Einträgen, Cursor-Validierung, lesbare Einträge und Fehler bei veralteten/ungültigen Cursorn                  | Keine Aussage über Snapshot-Semantik mit mehreren gleichzeitigen Schreibern in Produktion                                                      |
| Veraltete Funktionen     | Sampling/Roots/Unterscheidungen bei Logging, aktuelle Alternativen, optionale Abonnements/Kennzeichnung von Fortschritt und Tasks-Erweiterung                | Keine Aussage, dass jede optionale Erweiterung bereitgestellt oder getestet wurde                                            |
| OAuth und Autorisierung | Zuständigkeiten von Ressourcenserver gegenüber Client/Anbieter, Audience/Issuer/Scope-Prüfungen, keine Token-Weitergabe, CIMD/PKCE/SSRF-Hinweise | Interaktive Issuer-Integration und produktive Kontrollen für mehrere Mandanten nicht verifiziert                              |
| Vertrauen und Seiteneffekte  | Aufrufergebundene Autorisierung, begrenzte Eingaben, minimale Berechtigungen, nicht vertrauenswürdige Tool-Inhalte und Hinweise zum Abgleich                      | Keine allgemeine Aussage, dass Handles, Annotationen oder Inhaltsfilter die Autorisierung durchsetzen                         |

Eine Suche nach veralteten Mustern im versionskontrollierten Quelltext ergab **19** Treffer, die klassifiziert und nicht
blind entfernt wurden: vier gültige C# stdio-Builder-Aufrufe, sechs Assertions, dass
Session-Header fehlen, eine eingebettete Assertion zur MRTR-Sampling-Methode, eine RSA
Schlüsselgenerator-Initialisierung und sieben Verwendungen/Tests der SDK `ClientSession`
Klasse. Diese belegen kein veraltetes Verhalten auf Protokollebene. Historische Vergleiche,
explizite externe Kompatibilitätsmodi, CLI-Aliase und Erläuterungen
zu veralteten Funktionen bleiben bewusst gekennzeichnet.

Eine gezielte unabhängige statische Prüfung geänderter Vertrauensgrenzen im Produktionscode
meldete **keine neuen mit hoher Sicherheit festgestellten Schwachstellen im Quelltext innerhalb ihres geprüften
Umfangs**. Es handelte sich nicht um eine baseline-weite Sicherheitsbewertung oder eine Bewertung von Laufzeit, Abhängigkeiten, Deployment oder eine formale
Sicherheitsbewertung. Die eingeschränkte Beweislage weist weiterhin Grenzen bei SDK-Randfällen auf; kein
sensibler Befund wurde als öffentliche Sicherheitsmeldung veröffentlicht.

## Scanner-Nachweise und Lücken

| Prüfung                           | Aktuelle Nachweise                                                                                                              | Einschränkung                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Ursprüngliche GitHub-Alert-Bereiche    | Alle 185 ursprünglichen IDs wurden beim Snapshot vom 3. Dezember abgeglichen: 182 offen und drei wegen einer veralteten Baseline bereits behoben; 182 lokal neu als unauffällig eingestuft       | Historischer, nicht aktueller Alert-Status; weder Abdeckung neuer Sicherheitsmeldungen noch dieser Arbeit zugeschriebene Schließungen im Live-System         |
| npm-Audits                      | Mehrere eingegrenzte Audits bestanden; mehrere abschließende Aktualisierungen lieferten HTTP `429`; TLS-Fehler am direkten Endpunkt wurden dokumentiert            | **NICHT VERIFIZIERT** bei fehlgeschlagenen Prüfungen; frühere rein sicherheitsbezogene Abhängigkeitsgraphen sind keine Audit-Ergebnisse der aktuellen Migration             |
| NuGet                           | Zwölf Projektscans meldeten bei den Prüfungen der kompilierten Projekte keine bekannten Schwachstellen                                           | Kein Nachweis für die gesamte Anwendungssicherheit                                                                        |
| Cargo                           | Sechs native Audits bestanden nach der Behebung; informative Wartungswarnungen blieben bestehen                                       | Treffer auf Sicherheitsmeldungen und Anzahlen von GitHub-Alert-Instanzen sind unterschiedliche Messgrößen                                     |
| Java dependency-check           | NVD-Datenbank/API-Zugriff unvollständig                                                                                            | **NICHT VERIFIZIERT**, kein Scan ohne Befunde                                                                             |
| Python                          | Frühere native Audit-Nachweise bleiben bestehen; neue Umgebungen mit festgelegten Versionen lassen sich wiederherstellen und bestehen `pip check`                                  | Abhängigkeitskonsistenz ist kein Schwachstellenscan; frühere Ergebnisse bescheinigen nicht jede endgültige Umgebung |
| Optionaler Inspector-Quellcode-Build | Explizite Overrides aus Modul 10: Audits für Root, Web und Launcher ergaben null; die separate Aktualisierung des CLI-Unterprojekts schlug fehl `429`/TLS | Quellcode-Release, npm-Veröffentlichung, CLI, GUI und Audit des gesamten Projektbaums sind separate Aussagen                           |
| CodeQL                          | PR-Prüfungen für Modul 03 bestanden fünf Sprachanalysen; der [`main` Lauf auf `5fea3b7`][main-codeql] bestand alle sechs (ergänzt Actions)   | Beobachtete Läufe belegen keine repository-weite Konfiguration; die Einstellungen für das Standard-Setup sind **NICHT VERIFIZIERT**       |
| Geheimnisse                         | Der abschließende geschwärzte Scan des Arbeitsverzeichnisses fand ein unverändertes, abgelaufenes Labor-JWT; keine bestätigten gültigen Zugangsdaten; API nicht zugänglich         | Weder eine Prüfung der aktuellen Gültigkeit von Zugangsdaten noch ein vollständiger Verlaufsscan; keine Rotation oder Umschreibung des Verlaufs                      |

Inspector-CLI-Prüfungen verwendeten den offiziellen Quellcode-Commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Die Ausführung der Version `2.17.0` wurde
anhand dieses Quellcodes nachgewiesen. Die Übereinstimmung mit der npm-Veröffentlichung blieb nicht überprüfbar.
Modul 10 dokumentiert eng begrenzte, reproduzierbare Overrides für optionale Tools und einen separaten
GUI-Nachweis; diese Ergebnisse bescheinigen nicht den unveränderten CLI-Projektbaum, der andernorts verwendet wurde.

## CI, Update-Abdeckung und Reproduktion

[PR #1281][pr1281] ergänzte pfadgefilterte native Validierung, Manifest-Erkennung,
Abhängigkeitsbeziehungen gemeinsamer Testsuiten und Dependabot-Abdeckung. Er wurde gemergt in
`main`.

### Aktuelle Nachweise aus gehosteten Läufen auf `main`

Auf `main` Commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, der alle
Migrations- und Beginner-Journey-PRs enthält:

- Der [Lauf zur Beispielvalidierung][main-ci] (Push-Ereignis; [Workflow
  Definition](.github/workflows/samples-ci.yml)) **war erfolgreich: 29 von 29 Jobs
  bestanden**. Diese umfassen den Auswahljob sowie **28 native Ausführungseinheiten**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet und 9 pip). Keine wurde übersprungen.
- Der [CodeQL-Lauf][main-codeql] bestand alle **sechs** Analysejobs: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin und C#. GitHub meldete
  als Ereignis `dynamic`; die tatsächlich wirksame Konfiguration des Standard-Setups bleibt
  **NICHT VERIFIZIERT** (siehe [die Einstellungstabelle](#historical-security-alert-snapshot-and-local-applicability)).
- Ein lokaler erneuter Lauf bei demselben Commit bestand **50** Infrastruktur-Regressionstests
  (der frühere Snapshot unten verzeichnete 49). Der vollständige Auswahlbericht
  fand erneut **71** Ökosystem/Verzeichniseinträge, die **99** versionskontrollierte
  Manifest- und Lock-Dateien, **28** ausführbare Einheiten und **43** durch eine gemeinsame Testsuite abgedeckte Mitglieder
  umfassen.

Die späteren Beginner-Journey-PRs betreffen überwiegend Dokumentation, aber vier davon
(#1323, #1325, #1329 und #1332) änderten auch Notebooks, Code oder Tests, und
PR #1332 änderte die Beispielregistrierung. Diese Änderungen entstanden nach den Nachweisen
des Modul-Trackers vor dem Merge; der erfolgreiche gehostete Lauf auf `main` deckt sie ab.
Dieser Lauf belegt weder den Zugriff auf Live-Anbieter noch das Verhalten grafischer Tools oder
assistiver Technologien, die Vertraulichkeit von Token-Dateien unter Windows oder jedes Inline
Dokumentationsbeispiel.
Die Module 00, 01 und 12 haben keine gehostete Ausführungseinheit; ihre Nachweise sind die
oben erfassten früheren lokalen und Inline-Prüfungen, nicht die gehostete Matrix.

### Historische Nachweise vor dem Merge

Beim früheren integrierten Quellcode-Snapshot (`a76d99d1…`):

- **77** ursprüngliche Audit-Kandidaten behalten explizite Klassifizierungen.
- **71** gefundene Ökosystem/Verzeichniseinträge umfassen **99** versionskontrollierte Manifest
  und Lock-Dateien.
- **28** native Ausführungseinheiten decken sich selbst und **43** Mitglieder gemeinsamer
  Testsuiten ab; keiner dieser 71 Einträge wird stillschweigend verworfen.
- **49** Infrastruktur-Regressionstests bestanden, darunter die tatsächliche Dependabot-YAML
  Abdeckung, das Routing von Standalone-Client/Paginierungs/Hilfsfunktionen und versionskontrollierte Solution
  Pfade.
- Das neu generierte statische Inventar fand **72** Abhängigkeitserklärungen und
  parste **96** Python-Dateien. Syntaxanalyse ist keine Programmausführung.

Die Zahlen verwenden unterschiedliche, explizite Bezugsgrößen. Eine gemeinsame Testsuite wird nicht
für jedes Produktionsprojekt wiederholt. Inline-Markdown-Beispiele werden nicht alle vom
Workflow ausgeführt; der separate Nachweis für vier Sprachen aus Modul 01 darf nicht
als Abdeckung durch die gehostete Matrix dargestellt werden.

Die genauen Argument-Arrays für Installation/Build/Test je Einheit werden in
[der Beispielregistrierung](../../.github/samples.json) gepflegt und in
[der Runner-Dokumentation](.github/scripts/README.md)erläutert. Fehlende Befehle, Exit-Codes
ungleich null und eine leere Testsuche führen zu Fehlern statt zu übersprungenen Prüfungen.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Der obige Befehl erstellt einen lokalen Auswahlbericht; generierte Protokolle
oder authentifizierte Exporte dürfen nicht committet werden. Die Kompilierung der Python-Syntax ist kein Paket-Build,
und ein erfolgreicher Selektor bedeutet keine erfolgreiche Anwendungsmatrix.

Der [erste Integrationslauf][initial-ci] scheiterte an einem falschen Solution
Pfad für Modul 04 und fehlenden früheren Modul-08/10-Manifesten. Letztere wurden durch
ihre Migrationen bereitgestellt. Ein zweiter Lauf bestätigte den Fehler im Solution-Pfad. Er wurde
korrigiert in PR #1281, mit einem Regressionstest, der vor der Korrektur fehlschlägt. Der
zweite Lauf bestand seine übrigen 28 Jobs, einschließlich der Ersatzlösungen für Modul 08/10.
Der [korrigierte Lauf mit kombinierten Quellen][final-ci] validierte die Revision vor dem Merge
`a76d99d1…`: **ERFOLG, 29 von 29 Jobs bestanden**. Dazu gehörten der Discovery-
und Infrastrukturjob sowie alle **28 nativen Ausführungseinheiten**. Kein Job war
ausstehend, abgebrochen, fehlgeschlagen oder übersprungen, als das endgültige Ergebnis abgerufen wurde. Dokumentierte
Testfallüberspringungen, etwa beim Live-Datenbankfall, gelten weiterhin; erfolgreiche Jobs
belegen weder die Abdeckung von Live-Integrationen noch jedes Inline-Dokumentationsbeispiel.

### Integrationsverlauf

Die Modul-PRs wurden als native Stacks und unabhängige PRs vorbereitet und anschließend
am 3. Dezember 2026 in `main` gemergt. Die frühere Review-Reihenfolge bleibt
als Referenz erhalten:

- Nativer Stack **1287**: [#1278][pr1278] dann [#1284][pr1284].
- Nativer Stack **1299**: [#1279][pr1279], [#1289][pr1289], dann [#1301][pr1301];
  Die .NET-Suite von Modul 04 verwendet den Helper von Modul 03.
- Nativer Stack **1300**: [#1277][pr1277] dann [#1290][pr1290].
- Die übrigen Modul-PRs waren unabhängig. Aktualisierungen historischer Dokumente im Repository-Stamm
  finden sich in [#1280][pr1280]; dieser Bericht und die CI-Infrastruktur finden sich in
  [#1281][pr1281].

Stack-Basis/Reihenfolge/Head/Queue-Guards wurden vor der Registrierung geprüft und die exakten
Nachbedingungen anschließend verifiziert. Die Stack-Registrierung selbst hat **nicht** PRs
gemergt, Auto-Merge aktiviert, Warnungen verworfen, Branches anderer Eigentümer gerebast oder
Einstellungen geändert. Die anschließenden Merges sind im PR-Verlauf dokumentiert.

## Dokumentation und verbleibende Betreiberaufgaben

Die ursprünglich bestätigten fehlenden lokalen Referenzen und stillgelegten Ziele wurden
über die jeweils zuständigen Modul-PRs repariert oder entfernt. Ersatzlinks wurden
geprüft, nicht geraten. Zugriffsbeschränkte/bedingte Ziele bleiben
ausdrücklich ungeprüft. Lint-Nachweise für einen begrenzten Bereich belegen keinen fehlerfreien
Zustand des gesamten Repositorys: Verbleibende Formatierungsbefunde, insbesondere lange Zeilen in den Modulen 01/02/04 und
einigen fortgeschrittenen Materialien, sind in den jeweiligen PRs offengelegt. Eine vollständige
Markdown-Linkprüfung vor dem Merge löste **818 lokale Referenzen** in **174
Dokumenten**. auf. Von **449 externen Zielen**, **441** lieferten 441 erfolgreiche Antworten; acht bleiben
aufgrund verweigerter/bedingter Antworten, Netzwerk-Zeitüberschreitungen oder zweier
GitHub-Seiten zur Social-Navigation mit anonymem HTTP-404 ungeprüft. Anker, rohes HTML,
Laufzeit-URLs und das Verhalten der Oberfläche im angemeldeten Zustand wurden nicht zertifiziert. Ein separater rein lokaler
Prüflauf über die englischen Dokumente bei dieser Aktualisierung (außerhalb von `translations/` und
`translated_images/`) fand **1.520 lokale Dateireferenzen** in **175 Dokumenten**
und kein tatsächlich fehlendes Ziel; der einzige gemeldete Eintrag ist ein durch einen Code-Fence
verursachter Fehlalarm in `03-GettingStarted/10-advanced/README.md`. Dabei wurde eine andere
Zählmethode als bei den historischen Zahlen oben verwendet, weshalb die beiden Datensätze nicht
vergleichbar sind; externe Links wurden nicht erneut geprüft und bleiben **UNGEPRÜFT**
für den gemergten Stand.

Jede geänderte englische Markdown-Quelle muss nach dem Review neu übersetzt werden. Jeder
Modul- und Beginner-Journey-PR führt seine exakten Quellpfade auf; der zugriffsbeschränkte
abschließende `retranslation-paths.json` enthält die Gesamtmenge für die Migrations-PRs. Diese
Aktualisierung ändert auch `README.md`, `changelog.md` und `REMEDIATION_REPORT.md`.
Generierte Übersetzungen dürfen nicht von Hand bearbeitet werden. Seit dem `main` Commit `5fea3b7`hat kein Commit
verändert: `translations/` seit dem 2. Dezember 2026. Daher hinken die übersetzten Kopien
den gemergten englischen Änderungen hinterher. Nur `samples-ci.yml` wird unter
`.github/workflows/`nachverfolgt; der Übersetzungsworkflow, der `AGENTS.md` auf
verweist, ist in diesem Checkout nicht vorhanden. Maintainer müssen den gepflegten
Co-op Translator-Prozess bestätigen, statt anzunehmen, dass die Neugenerierung stattgefunden hat.

Die verbleibenden Maßnahmen erfordern einen autorisierten Maintainer oder eine genehmigte Umgebung:

1. Nachdem die PRs gemergt wurden, alle paginierten Warnungsexporte und neue
   native Advisory-Scans erneut ausführen und mit dem obigen historischen Snapshot vergleichen.
   Gemergte Patches nicht als geschlossene Warnungen betrachten. Die drei
   veralteten Baseline-Einträge vor einer Verwerfung abgleichen.
2. Secret Scanning, Push Protection, Sicherheitsupdate-Einstellungen und
   tatsächliche CodeQL-Abdeckung bestätigen. Für sensible Meldungen MSRC befolgen.
3. Live-Prüfungen für Issuer/PKCE/CIMD, Datenbank/RLS, Modell, Cloud/Proxy, UI und
   Deployment mit genehmigten Ressourcen und Zugangsdaten abschließen. Mocks
   oder Loopback-Fixtures nicht mit diesen Integrationen gleichsetzen.
4. Einschränkungen der Upstream-SDKs und blockierte Scanner-Nachweise prüfen und die
   vollständige Konformitätssuite verifizieren, bevor volle Konformität behauptet wird.
5. Übersetzungen über den gepflegten Prozess neu generieren und dessen
   Ausführung bestätigen, da die gemergten englischen Änderungen noch nicht darin enthalten sind.

**Fazit:** Die Migrations- und Beginner-Journey-Änderungen sind gemergt in
`main`. Bei `5fea3b7`waren die gehosteten Sample-Validierungs- (29 von 29 Jobs) und CodeQL-
(sechs von sechs Analysen) Läufe erfolgreich, proprietäre Lehrbeispiele verfügen über aktuelle
funktionierende Offline-Ersatzlösungen, und verbleibende Lücken sind dokumentiert. Der aktuelle
Status im Security-Tab wurde für diesen Bericht nicht erneut abgefragt: Die 182 offenen Warnungen
im historischen Snapshot stammen aus der Zeit vor den Merges und sind keine aktuelle Zahl.
Eine vollständige Deployment-, Scanner- und Protokollzertifizierung ist **nicht nachgewiesen**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->