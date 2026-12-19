<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Bericht zur Behebung von Mängeln im MCP-Lehrplan

## Fazit und Umfang

**Status aktualisiert am 3. Dezember 2026 anhand von `main` bei
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Die nachfolgend beschriebenen Migrations-PRs
(#1277 bis #1302) und die PRs zur Einsteiger-Journey (#1318 bis #1332) sind
in `main`gemergt; bei der Prüfung dieses Status waren keine weiteren PRs offen. Beispiele aus erster Hand zielen auf MCP
ab, mit nativen Nachweisen für die Offline-Ausführung der `2026-07-28`nachfolgend aufgeführten Bereiche. Dies ist
keine Sicherheitsfreigabe und keine Zertifizierung sämtlicher **SDKs, Deployments, externer Integrationen oder Dokumentationsbeispiele
SDKs, Deployments, externen Integrationen oder Dokumentationsbeispiele**.

Das ursprüngliche Audit begann bei `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Die
kombinierte Revision zur Quellenvalidierung ist
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Die nach Modul aufgeschlüsselten Nachweise unten wurden
anhand dieser Revisionen vor dem Merge erfasst und sind **historisch**; die aktuellen
gehosteten Nachweise finden sich unter [CI, Update-Abdeckung und
Reproduktion](#ci-update-coverage-and-reproduction). Dieser Bericht ersetzt die
Aussagen zum Migrationsstatus im datierten [historischen Audit](AUDIT_REPORT.md); er
ändert die ursprünglichen Ergebnisse dieses Audits nicht.

Die Module **00 bis 12** sind abgedeckt. Die generierten `translations/` und
`translated_images/` wurden weder bearbeitet noch als Programme aus erster Hand gezählt.
Ungekürzte authentifizierte Sicherheitsexporte, das vollständige Warnungsregister, Sicherheitsnachweise der Quellen
und detaillierte Befehlsprotokolle verbleiben in eingeschränkten Sitzungsartefakten und nicht in
diesem öffentlichen Repository.

## Offizielle Ausgangsbasis

Offizielle Release-/Spezifikationsquellen wurden am 2.–3. Dezember 2026 geprüft. Der
vollständige Versionsverlauf der Spezifikations-Releases enthielt keine neuere stabile Revision und keine
neuere RC. Die ältere `2026-07-28-RC` ist nicht die endgültige Revision.

| Komponente                            | Festgestelltes Ziel                                          | Offizielle Nachweise                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, endgültige                                      | [Spezifikation][spec], [Release][spec-release], [Changelog][spec-changelog]                |
| Python-SDK                           | `mcp==2.3.0`                                             | [Release][python-release]                                                                  |
| TypeScript-SDK                       | Modularer Client/Server/Core `2.4.0`; Node-Adapter `2.1.2` | [Release][typescript-release]                                                              |
| Legacy-Monolithpaket für TypeScript | `@modelcontextprotocol/sdk` Release `1.32.2`             | [Release][legacy-typescript-release]; kein monolithisches SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Release][csharp-release]                                                                  |
| Java-SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust-SDK                             | `rmcp` `3.12.1`                                          | [Release][rust-release]                                                                    |
| Go                                   | Nicht zutreffend                                           | Kein nachverfolgter Go-Quellcode oder `go.mod` im Umfang                                                  |
| MCP Inspector                        | Offizielles Quellcode-Release `2.17.0`                         | [Release][inspector-release]; Quellcodeausführung, keine erfolgreiche Installation eines npm-Artefakts |
| Sicherheit / Autorisierung             | Revision `2026-07-28`                                    | [Sicherheitsleitfaden][security-spec], [Autorisierung][authorization-spec]                    |

Die getesteten Toolchains waren Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
Runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`und Rust `1.100.1`.
Dies sind **getestete Versionen**, kein Nachweis, dass jede angegebene Mindestruntime
funktioniert. Tools und Umgebungen waren isoliert; globale Runtimes, Zugangsdaten,
Sicherheitseinstellungen oder Zertifikatsprüfungen wurden nicht geändert.

## Historischer Snapshot von Sicherheitswarnungen und lokale Anwendbarkeit

> **Historischer Snapshot, kein aktueller Warnungsstatus.** Alles in diesem Abschnitt
> wurde am 3. Dezember 2026 ungefähr zwischen 02:00 und 02:32 UTC erfasst, bevor die
> Migrations-PRs gemergt wurden. Der aktuelle Warnungsstatus wurde für diesen
> Bericht nicht erneut abgefragt und wird hier nicht behauptet. Die gemergten Änderungen belegen nicht, dass eine
> GitHub-Warnung geschlossen ist. Ein autorisierter Maintainer sollte den Reiter „Security“ prüfen
> und die paginierten Abfragen erneut ausführen (siehe [verbleibende Arbeit der Betreiber
> Aufgaben](#documentation-and-remaining-operator-work)).

Die abschließende paginierte API-Abfrage am **3. Dezember 2026, etwa 02:00
UTC**, lieferte zunächst dieselben **185 Datensatz-IDs** wie die ursprüngliche
Abfrage. Alle Seiten wurden erfasst. Wichtig: Der mit
`state=open` abgefragte Endpunkt **enthielt einen Datensatz, der bereits am 23. Oktober als behoben markiert worden war**. Eine
unabhängige wiederholte Abfrage bestätigte diese Abweichung. Zählte man die tatsächlichen Datensatzstatus, ergaben sich
184 offene Warnungen **statt 185. Der historische Export wird beibehalten,**, ohne den behobenen Datensatz stillschweigend zu löschen. Eine abschließende Abfrage um
02:32 UTC **ergab**
182 offene Datensätze sowie diesen bereits behobenen Datensatz **Direkte einzelne**. API-Abfragen bestätigten, dass die beiden übrigen kritischen Datensätze, die im Ausgangsstand veraltet waren, um
02:28 UTC behoben wurden. Die Behebung wird nicht den Migrations-PRs zugeschrieben, die zu diesem Zeitpunkt noch
nicht gemergt waren.
nicht gemergt waren.

| Schweregrad  | Zuvor offen | Abschließend offen | Lokal neu außerhalb des ursprünglichen Bereichs | Während des Audits behoben, im Ausgangsstand veraltet | Lokal weiterhin im ursprünglichen Bereich |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritisch  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Hoch      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Mittel    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Niedrig       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Gesamt** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Dies sind **Anzahl der Warnungsinstanzen**, keine eindeutigen Hinweise oder nachgewiesenen Exploit-
Pfade. Beim Abgleich wurde der für jede Warnung angegebene Bereich mit den ursprünglichen
und eingecheckten Integrations-Lockdateien verglichen:

- **75** Instanzen betreffen beibehaltene Pakete außerhalb ihrer ursprünglichen Bereiche.
- **98** Instanzen betreffen Pakete, die in den neu generierten Abhängigkeitsbäumen fehlen.
- **9** Instanzen betreffen entfernte, veraltete gebündelte Abhängigkeitsmanifeste.
- **2 zunächst offene Datensätze** waren bereits in der Ausgangsbasis behoben und wurden während des Snapshots
  von GitHub als behoben markiert.
- **1 weiterer behobener Datensatz** war ebenfalls bereits in der Ausgangsbasis behoben.

Nichtvorhandensein ist kein Testergebnis: Nachweise zu Ersatzprogrammen sind
separat erfasst. Ein lokaler Bereichsabgleich ist kein erneuter Scan aller Warnungen, keine Zurückweisung einer Warnung
und kein Schließen durch GitHub. Die Zähler der Push-Banner stimmten mit den jeweiligen
tatsächlich offenen Status überein, nicht mit der ungefilterten Anzahl zurückgegebener Zeilen.

| Quelle oder Einstellung                  | Festgestelltes Ergebnis (Snapshot)                   | Verbleibende Maßnahme                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Offene Dependabot-Warnungen / zurückgewiesen        | `182` / `0`; ein zusätzlicher behobener Datensatz wurde zurückgegeben | Führen Sie die paginierte Abfrage erneut aus und prüfen Sie die Status, nachdem die PRs gemergt wurden                  |
| Offene Code-Scanning-Warnungen          | `0`                                          | Leiten Sie aus einer leeren Liste keine vollständige Scannerkonfiguration ab                            |
| Repository-Ratschläge              | `0`                                          | Kein Beweis dafür, dass keine unbekannten Fehler vorliegen                                               |
| Warnungen des Secret-Scannings             | **NICHT VERIFIZIERT**, HTTP `404`                   | Der Administrator muss zwischen nicht verfügbarem Zugriff und deaktiviertem Scanning unterscheiden                  |
| Offene, von Dependabot erstellte PRs       | `0`                                          | Die Behebungs-PRs wurden manuell vorbereitet und nicht vom Bot erstellt                                   |
| CodeQL-Konfiguration für die Standardeinrichtung | **NICHT VERIFIZIERT**, HTTP `403`                   | Der Administrator muss die wirksamen Einstellungen prüfen                                             |
| Sicherheitsupdates / Warnungseinstellungen | **NICHT VERIFIZIERT**, HTTP `404`                   | Es wurden keine Einstellungen geändert                                                                  |
| Private Meldungen                  | API lieferte `enabled: false`                | Befolgen Sie [SECURITY.md](SECURITY.md) und MSRC; aktivieren Sie ohne Genehmigung keine Alternative |

Das private **Warnungsregister mit 185 Zeilen** enthält alle 182 Datensätze, die zum Zeitpunkt des
Snapshots offen waren, sowie die drei im Ausgangsstand veralteten, bereits behobenen Datensätze. Es enthält Quell-/ID,
GHSA/CVE, CVSS, Paket-/Ökosystem, Manifest- und Ausgangszeilen, Beispiel, betroffenen
Bereich, erste gepatchte Version, Abhängigkeitsbeziehung, Bot-PR-Status, Alter in UTC
sowie Ausgangs- und/aktuelle Versionen, GitHub-Status, Behebungsgruppe und Einstufung. Fehlende API-
Daten sind ausdrücklich als **NICHT VERIFIZIERT**. gekennzeichnet. Die drei im Ausgangsstand veralteten Einträge werden diesen
Änderungen nicht gutgeschrieben und wurden nicht zurückgewiesen. Diesen Arbeiten wird keine Live-Schließung
gutgeschrieben.

### Gruppen zur Behebung von Abhängigkeiten

Alle acht nachfolgenden PRs wurden am 3. Dezember 2026 in `main` gemergt.

| Umfang                     | Neu behobene ursprüngliche Instanzen | Sicherheits-PR     | Aktuelle Migration |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, einschließlich Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Die vollständige Migration von Modul 04 (#1301) ersetzt das minimale Legacy-Abhängigkeits
update (#1282); beide wurden gemergt. Die Instanzzahlen entsprechen dem Abgleich mit den ursprünglichen Bereichen,
der im obigen Snapshot dokumentiert ist, und sind keine aktuellen Warnungszahlen.

## Migration und native Ausführung: Tracker

Alle PRs in dieser Tabelle wurden am `main` (3. Dezember 2026)in
gemergt. Die lokalen `main`Nachweise wurden für den Quellcode jedes PRs vor dem Merge erfasst, nicht für
; der spätere `main` gehostete Lauf am [wird unter
CI, Update-Abdeckung und](#ci-update-coverage-and-reproduction). **Reproduktion** PASS
bedeutet, dass die genannte
lokale Prüfung anhand des erfassten Quellcodes erfolgreich war. Provider-Mocks testen die SDK-Integration, belegen aber keinen Live-Zugriff auf den Provider. Gemeinsame Suiten und überlappende
native/Inspector-Prüfungen dürfen nicht als unabhängige Anwendungszahlen addiert werden.
Prüfungen dürfen nicht als unabhängige Anwendungszahlen addiert werden.

| Modul | Maßnahme und Nachweis                                                                                                                                                                                                                   | Gemergter PR       | Ausdrückliche Abgrenzung                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Korrigierte Host-/Client- und/Modellrollen, Discovery, MRTR, Föderation und Aussagen zur Datenkontrolle; vier lokale Referenzen und gezielter Markdown-Linting-Lauf erfolgreich                                                                                           | [#1293][pr1293] | Drei Diagramme anhand der Quellen geprüft, nicht gerendert                                                                                  |
| 01     | Erfundene,/veraltete APIs für vier Sprachen ersetzt; C-#/Java-Kompilierung, Python-/JS-Laden/Syntaxprüfung erfolgreich; 36 begrenzte echte Wire-Austausche; abschließende JSON-Schema-Prüfungen                                                                                | [#1302][pr1302] | Inline-Beispiele separat getestet; vollständige Upstream-Konformität nicht zertifiziert                                                    |
| 02     | Aktuelle OAuth-/Sicherheitslektionen und geschütztes Beispiel mit offiziellem SDK; saubere npm-Installation/Build, 21 Tests, separate geschützte Inspector-List-/Aufrufe                                                                                      | [#1284][pr1284] | Browser-/Provider-/CIMD-/Cloud-Integration und abschließende Aktualisierung der Warnungen bleiben unverifiziert                                          |
| 03     | Alle 14 npm-Roots wiederhergestellt; 13 Builds plus JS-Syntaxprüfung, sechs gezielte Suiten und 14 zentrale Protokollprüfungen; sieben .NET-Builds/gemeinsamer Smoke-Test; sechs Java-Roots/19 Tests; sechs native Rust-Gruppen; 46 Python-Prüfungen                              | [#1289][pr1289] | Ein Timeout beim Start eines Python-Kinderprozesses trat auf; der unveränderte vollständige Wiederholungslauf war erfolgreich; Live-Modelle/Identität/Editor/Deployment unverifiziert |
| 04     | JS- und/TS: vier echte Protokolltests; Python-/Paginierung: fünf Tests und beide dokumentierten Clients; eigenständiger .NET- und Aspire-verwalteter HTTP-Smoke-Test; drei Java-Tests und sauberes verify; acht Inspector-Operationen                                | [#1301][pr1301] | Abschlussdaten sind ausdrücklich simuliert; Cloud-Deployment und abschließende Aktualisierung des npm-Audits unverifiziert                              |
| 05     | Legacy-Backchannels durch explizite aktuelle Abläufe, vom Provider verantwortete Aufrufe und ausführbare Beispiele ersetzt; 31 Python-Prüfungen, vier Java-Tests, Offline-Prüfungen für Notebooks und fünf Inspector-Operationen                                      | [#1285][pr1285] | Live-Azure-/Foundry-/Such-/Broker-/Qualitätsprüfung und NVD-Scan unverifiziert                                                             |
| 06     | Erfundene Standardbibliotheks-/Beitrags-APIs durch einen begrenzten echten CSV-Server ersetzt; sechs Tests, dokumentierter Client und Inspector-List-/Filter-Aufruf erfolgreich                                                                                   | [#1296][pr1296] | Kein URL-/Dateizugriff; Veröffentlichung und andere Plattformen unverifiziert                                                                 |
| 07     | Nicht unterstützte APIs ersetzt/Statistiken/Compliance-Behauptungen durch drei synthetische, quellenbasierte Szenarien; neun Tests, Client- und Inspector-Liste/Dezimalverlust-Call bestanden                                                                  | [#1298][pr1298] | Keine klinische Validität oder Live-EHR/Finanzen/Anbieter-Claim; Unterstützung externer Serverrevisionen nicht verifiziert                          |
| 08     | Unvollständigen Pseudocode durch aktuelle Dokumentensuche und Client-Workflow ersetzt; sieben neue Tests, sechs beibehaltene SQLite-Sidecar-Tests und Inspector-Liste/Lookup-Call bestanden                                                               | [#1297][pr1297] | Sidecar ist ein gewöhnlicher Python-Helfer, kein MCP-Endpunkt                                                                     |
| 09     | Chainlit entfernt/Semantic Kernel `mcp<2` Blocker; aktueller lokaler stdio/HTTP-Standard und begrenzte Study-Plan-CLI; 11 unittest-Prüfungen, Kompilierung und dokumentierte Befehle erfolgreich                                                           | [#1286][pr1286] | Der öffentliche Learn-Endpunkt lehnte moderne Discovery ab; optionale explizite Legacy-Interoperabilität ist davon getrennt                        |
| 10     | Aktuelle SDK-Labs vereinheitlicht und veraltete gebündelte Inspector-Verzeichnisse entfernt; 17 Tests in hashgesperrten pip- und eingefrorenen uv-Umgebungen; echte Listener, Chromium, temporäres Git und erfasster Editorstart; CLI- und tatsächlicher Inspector-GUI-Nachweis | [#1290][pr1290] | Live-Inferenz, authentifiziertes Toolkit/Copilot-UI, externer Klon und tatsächliche Editor-GUI nicht verifiziert                             |
| 11     | Eine kanonische Datenbank hinzugefügt/RAG-App für die 13 Lektionen; 39 Tests bestanden, ein Live-Datenbank-Test übersprungen; Regressionstest für tatsächliche Discovery und Inspector-Tool-Prüfungen                                                                                 | [#1283][pr1283] | Live-PostgreSQL/RLS, Identität, Embeddings, Deployment und Last nicht verifiziert                                                     |
| 12     | Tooling-Setup und Kompatibilität korrigiert/Sicherheitsgrenzen; lokale und externe Ziele erfolgreich; vorhandener Calculator und rohe moderne Prüfungen erfolgreich                                                                                   | [#1288][pr1288] | Aktuelle App-UI/OAuth/Cloud-Schritte nicht ausgeführt                                                                                 |

Das eingeschränkte aktuelle Inventar ergänzt die ursprünglichen 77 Kandidaten-Stammverzeichnisse
um neu eingeführte gemeinsame Testsuiten und Ersatzbeispiele. Es erfasst
deklarierte Abhängigkeiten getrennt von getesteten Laufzeitumgebungen und beobachtetem Wire-
Verhalten. Dokumentationslektionen, aggregierte Stammverzeichnisse, Notebooks, Helfer, Clients und
entfernte Startpakete werden nicht als unabhängig laufende Server ausgewiesen.
Aktuelle SDK-Deklarationen und Lockfiles bleiben zur Reproduzierbarkeit erhalten, passend zu
den erfassten nativen Nachweisen, nicht als dauerhafte Kompatibilitätsgarantien. Die alte
Einschränkung des Standards von Modul 09 wurde `mcp<2` entfernt. Keine beibehaltene Deklaration
verhindert eine Korrektur der ursprünglichen Warnungsbereiche; diese Schlussfolgerung ersetzt keine blockierten neuen Advisory-Scans.
Das private Inventar der Pin-Entscheidungen
unterscheidet tatsächliche SDK-Deklarationen von Treffern einer allgemeinen Suche nach Projektnamen oder
Eigenschaften.

## Änderungen an Protokoll und Sicherheitsleitlinien

| Anforderung             | Implementiert oder ausgeführt                                                                                                             | Einschränkung                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Zustandsloser Kern          | Tatsächliche Discovery; Anfrage `_meta`, Serveridentität, vollständige Ergebnisse; kein Legacy-Handshake/Session-Header in getesteten modernen Pfaden        | Keine erschöpfende Konformitätstestsuite für das Upstream-SDK                                                            |
| Transport               | Native stdio- und Streamable-HTTP-Clients/Server; modernes HTTP-Routing/Ergebnisprüfungen                                                  | Produktionsproxy, Browser, Deployment und Origin-Richtlinien müssen umgebungsspezifisch validiert werden              |
| MRTR                    | Tatsächliche clientseitige Eingabeauflösung/Anbieterintegration, typisierte Antworten und geschützter Zustand in den einschlägigen Beispielen                 | Integrität bedeutet weder einmalige Verwendung noch Idempotenz von Effekten; eine exakt autorisierte Wiederholung kann einen Effekt erneut auslösen |
| Discovery-Nachweis      | Python-Clients senden Discovery explizit, validieren `DiscoverResult`und übernehmen sie anschließend                                                   | Der erzwungene Modus `discover()` allein kann synthetische zwischengespeicherte Daten zurückgeben und ist kein Wire-Nachweis                       |
| Ergebnis/Cache-Verhalten   | Rohe Prüfungen decken `resultType`Cache-Felder, Serveridentität, deterministische Auflistung und ungültige/oder fehlende Eingaben in benannten Testsuiten ab       | Die Inspector-Normalisierung ist kein Nachweis für jedes rohe Feld                                                 |
| Seitennummerierung              | Unveränderlicher Katalog mit 12 Ressourcen, Seiten mit vier Einträgen, Cursor-Validierung, lesbare Einträge und veraltete/Fehler bei ungültigen Cursorn                  | Keine Behauptung über Snapshot-Semantik für mehrere Writer in der Produktion                                                      |
| Veraltete Funktionen     | Sampling/Roots/Unterscheidungen bei der Protokollierung, aktuelle Ersatzlösungen, optionale Abonnements/Kennzeichnung von Progress und der Tasks-Erweiterung                | Keine Behauptung, dass jede optionale Erweiterung bereitgestellt oder ausgeführt wurde                                            |
| OAuth und Autorisierung | Verantwortlichkeiten von Ressourcenserver und Client/Anbieter, Audience/Issuer/Scope-Prüfungen, keine Token-Weitergabe, CIMD/PKCE/SSRF-Leitlinien | Interaktive Issuer-Integration und Produktionskontrollen für mehrere Mandanten nicht verifiziert                              |
| Vertrauen und Nebenwirkungen  | An den Aufrufer gebundene Autorisierung, begrenzte Eingaben, minimale Berechtigungen, nicht vertrauenswürdige Tool-Inhalte und Leitlinien für den Abgleich                      | Keine allgemeine Behauptung, dass Handles, Anmerkungen oder Inhaltsfilter die Autorisierung durchsetzen                         |

Eine Suche nach veralteten Mustern in nachverfolgten Quellen ergab **19** Treffer, die klassifiziert statt
blind entfernt wurden: vier gültige Aufrufe des C-stdio-Builders, sechs Assertions, dass# Session-Header fehlen, eine Assertion zur eingebetteten MRTR-Sampling-Methode, eine Initialisierung des RSA-
Schlüsselgenerators und sieben Verwendungen
der SDK-Klasse in/Tests. Diese belegen kein Legacy-Wire-Verhalten. Historische Vergleiche, `ClientSession`
explizite externe Kompatibilitätsmodi, CLI-Aliase und Erläuterungen zu veralteten Funktionen
bleiben absichtlich entsprechend gekennzeichnet.
Eine gezielte, unabhängige statische Prüfung der geänderten Produktions-Vertrauensgrenzen

meldete
keine neuen hochgradig zuverlässigen Quellcode-Schwachstellen im geprüften **Umfang
Sie war keine umfassende Sicherheitsbewertung der gesamten Codebasis, Laufzeit, Abhängigkeiten, Bereitstellung oder formalen Sicherheit.**. Eingeschränkte Nachweise behalten Einschränkungen bei SDK-Grenzfällen bei; es
wurde kein sensibler Befund als öffentliches Advisory veröffentlicht.
Scanner-Nachweise und Lücken

## Prüfung

| Aktuelle Nachweise                           | Einschränkung                                                                                                              | Ursprüngliche GitHub-Warnungsbereiche                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Alle 185 ursprünglichen IDs mit dem Snapshot vom 3. Dez. abgeglichen: 182 offen und drei bereits im Ausgangsstand als behoben veraltet; lokal 182 neu bereinigt    | Historischer Stand, kein aktueller Warnungsstatus; keine Abdeckung neuer Advisories und keine diesem Vorhaben zugerechnete Live-Schließung       | npm-Audits         |
| Mehrere abgegrenzte Audits bestanden; mehrere abschließende Aktualisierungen ergaben HTTP                      | ; direkte TLS-Fehler des Endpunkts wurden dokumentiert `429`NICHT VERIFIZIERT            | **für fehlgeschlagene Fälle; frühere, nur auf Sicherheit bezogene Graphen sind keine Audit-Ergebnisse der modernen Migration** NuGet             |
| Zwölf Projektscans meldeten in den Prüfungen der kompilierten Eigentümer keine bekannten Schwachstellen                           | Kein Nachweis der Sicherheit aller Anwendungen                                           | Cargo                                                                        |
| Sechs native Audits nach Behebung bestanden; informative Wartungswarnungen bleiben bestehen                           | Treffer zu Advisories und Anzahl der GitHub-Warnungsinstanzen sind unterschiedliche Maße                                       | Java Dependency-Check                                     |
| NVD-Datenbank           | API-Zugriff unvollständig/NICHT VERIFIZIERT                                                                                            | **kein sauberer Scan**, Python                                                                             |
| Frühere native Audit-Nachweise beibehalten; neue gepinnte Umgebungen lassen sich einrichten und bestehen die Prüfungen                          | Abhängigkeitseinheitlichkeit ist kein Schwachstellen-Scan; frühere Ergebnisse zertifizieren nicht jede endgültige Umgebung `pip check`                                  | Optionaler Inspector-Quellcode-Build |
| Explizite Überschreibungen von Modul 10: Audits für Root, Web und Launcher ergaben null; Aktualisierung des separaten CLI-Unterprojekts scheiterte | TLS `429`/Quellcode-Release, npm-Veröffentlichung, CLI, GUI und Audit des gesamten Baums sind getrennte Aussagen | CodeQL                           |
| PR-Prüfungen für Modul 03 bestanden fünf Sprachanalysen; der                          | Lauf bei [`main` bestand alle sechs `5fea3b7`][main-codeql] umfasst Actions (Beobachtete Läufe belegen keine repositoryweite Konfiguration; Einstellungen des Standard-Setups sind)   | NICHT VERIFIZIERT **Secrets**       |
| Der abschließende Scan des Arbeitsbaums mit Schwärzung fand ein unverändertes, abgelaufenes Lab-JWT; keine bestätigten aktiven Zugangsdaten; API nicht erreichbar                         | Kein Nachweis der Gültigkeit aktiver Zugangsdaten oder vollständiger Historie; keine Rotation oder Umschreibung der Historie         | Inspector-CLI-Prüfungen verwendeten den offiziellen Quellcode-Commit                      |

. Die Ausführung der Version
`2069a1a4d8c777360621f4c90c04017012bd5fae`wurde anhand dieser Quelle `2.17.0` festgestellt. Die Übereinstimmung mit der npm-Veröffentlichung blieb ungeklärt.
Modul 10 dokumentiert eng begrenzte, reproduzierbare Überschreibungen für optionale Tools sowie einen separaten
GUI-Nachweis; diese Ergebnisse zertifizieren nicht den unveränderten CLI-Baum, der an anderer Stelle verwendet wird.
CI, Update-Abdeckung und Reproduktion

## PR

[fügte pfadgefilterte native Validierung, Manifest-Erkennung, #1281][pr1281] Abhängigkeiten gemeinsamer Testsuiten und Dependabot-Abdeckung hinzu. Sie wurde in
integriert
`main`.

### Aktuelle gehostete Nachweise am `main`

Bei `main` Commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, der alle
Migrations- und Beginner-Journey-PRs umfasst:

- Der [Validierungslauf des Beispiels][main-ci] (beim Push-Ereignis; [Workflow-
  Definition](.github/workflows/samples-ci.yml)) **erfolgreich: 29 von 29 Jobs
  bestanden**. Diese bestehen aus dem Auswahl-Job sowie **28 nativen Ausführungseinheiten**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet und 9 pip). Keiner wurde übersprungen.
- Der [CodeQL-Lauf][main-codeql] bestand alle **sechs** Analysen: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin und C#. GitHub meldete das
  Ereignis als `dynamic`; die effektive Konfiguration des Standard-Setups bleibt
  **NICHT VERIFIZIERT** (siehe [die Einstellungstabelle](#historical-security-alert-snapshot-and-local-applicability)).
- Ein lokaler erneuter Lauf mit demselben Commit bestand **50** Infrastruktur-Regressionen
  (der frühere Snapshot unten verzeichnete 49). Der vollständige Auswahlbericht
  ermittelte erneut **71** Verzeichniseinträge aus Ökosystemen, die/nachverfolgte **99** Manifest- und Lock-Dateien,
  ausführbare Einheiten und **28** durch eine gemeinsame Testsuite abgedeckte **43** Mitglieder umfassen.
  Die späteren Beginner-Journey-PRs sind größtenteils Dokumentation, aber vier davon

1329 und
(#1323, #1325, #änderten außerdem Notebooks, Code oder Tests, und #1332) PR
1332 änderte die Beispielregistrierung. Diese Änderungen erfolgten nach den #Nachweisen des Modult trackers vor dem Merge; der erfolgreiche gehostete Lauf bei
deckt sie ab. `main` Dieser Lauf belegt keinen Live-Zugriff auf Anbieter, kein Verhalten grafischer Tools oder
assistiver Technologien, keinen Datenschutz der Windows-Token-Datei und nicht jedes Inline-
Dokumentationsbeispiel.
Für die Module 00, 01 und 12 gibt es keine gehostete Ausführungseinheit; ihre Nachweise sind die
oben erfassten früheren lokalen und Inline-Prüfungen, nicht die gehostete Matrix.
Historische Nachweise vor dem Merge

### Beim früheren integrierten Quellcode-Snapshot

behalten die ursprünglichen Audit-Kandidaten ihre expliziten Klassifizierungen. (`a76d99d1…`):

- **77** Ermittelte Verzeichniseinträge aus Ökosystemen
- **71** umfassen/nachverfolgte Manifest- **99** und Lock-Dateien.
  Native Ausführungseinheiten decken sich selbst und
- **28** Mitglieder gemeinsamer Testsuiten ab; **43** keiner dieser 71 Einträge wird stillschweigend weggelassen.
  Infrastruktur-Regressionen bestanden, darunter tatsächliche Abdeckung der Dependabot-YAML-Datei,
- **49** eigenständiger Client,
  Seitennummerierung,/Helper-Routing und nachverfolgte Solution-/Pfade.
  Das neu erstellte statische Inventar fand
- Abhängigkeitsdeklarationen und **72** geparste
  Python-Dateien. Syntaxanalyse ist keine Programmausführung. **96** Die Zählungen verwenden unterschiedliche, explizite Nenner. Eine gemeinsame Testsuite wird nicht für

jedes Produktionsprojekt erneut gezählt. Inline-Markdown-Beispiele werden nicht alle vom
Workflow ausgeführt; die separaten Nachweise für vier Sprachen in Modul 01 dürfen nicht als
Abdeckung der gehosteten Matrix dargestellt werden.
Exakte Argumentarrays für Installation,

Build und/Tests je Einheit sind in/der Beispielregistrierung
[gepflegt und in](../../.github/samples.json) der Runner-Dokumentation
[erläutert. Fehlende Befehle, Rückgabewerte ungleich null](.github/scripts/README.md)und leere Testerkennung führen zum Fehlschlag, statt als Übersprünge zu gelten.
Der obige Befehl erstellt einen lokalen Auswahlbericht; generierte Protokolle

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

oder authentifizierte Exporte dürfen nicht committet werden. Die Python-Syntaxkompilierung ist kein Paket-Build,
und ein erfolgreicher Selektor bedeutet keine erfolgreiche Anwendungsmatrix.
Der

erste Integrationslauf [scheiterte an einem falschen Lösungspfad für Modul 04][initial-ci] und fehlenden Manifesten von Modul 08 und
10. Letztere wurden durch/ihre Migrationen bereitgestellt. Ein zweiter Lauf bestätigte den Fehler beim Lösungspfad. Er wurde
in PR
1281 korrigiert, mit einer Regression, die vor der Korrektur fehlschlägt. Der #zweite Lauf bestand die übrigen 28 Jobs, einschließlich der Ersatzlösungen für Modul 08 und
10./Der
korrigierte Lauf mit kombiniertem Quellcode [validierte die Revision vor dem Merge][final-ci] ERFOLGREICH, 29 von 29 Jobs bestanden
`a76d99d1…`: **Diese umfassten den Erkennungs-**. und Infrastruktur-Job sowie alle
28 nativen Ausführungseinheiten **Kein Job war**. ausstehend, abgebrochen, fehlgeschlagen oder übersprungen, als das Endergebnis abgerufen wurde. Dokumentierte
Überspringungen einzelner Testfälle, etwa beim Live-Datenbankfall, gelten weiterhin; erfolgreiche Jobs
belegen keine Live-Integrationsabdeckung oder die Ausführung jedes Inline-Dokumentationsbeispiels.
Integrationsverlauf

### Die Modul-PRs wurden als native Stacks und unabhängige PRs vorbereitet und anschließend

am 3. Dezember 2026 in
integriert. Die frühere Prüfungsreihenfolge bleibt zur `main` Referenz erhalten:
Nativer Stack

- danach **1287**: [#1278][pr1278] Nativer Stack [#1284][pr1284].
- , danach **1299**: [#1279][pr1279], [#1289][pr1289]Die .NET-Suite von Modul 04 verwendet den Helfer aus Modul 03. [#1301][pr1301];
  Nativer Stack
- danach **1300**: [#1277][pr1277] Die übrigen Modul-PRs waren unabhängig. Aktualisierungen historischer Dokumente im Stammverzeichnis [#1290][pr1290].
- befinden sich in
  ; dieser Bericht und die CI-Infrastruktur befinden sich in [#1280][pr1280]Basis des Stacks
  [#1281][pr1281].

Reihenfolge/Head/Queue-Guards wurden vor der Registrierung geprüft und die exakten/Nachbedingungen anschließend verifiziert. Die Stack-Registrierung
führte nicht **selbst zum Merge von** PRs, aktivierte kein Auto-Merge, schloss keine Warnungen, rebasete keine Branches anderer Verantwortlicher und änderte keine
.
Einstellungen. Die nachfolgenden Merges sind im PR-Verlauf dokumentiert.

## Dokumentation und verbleibende Arbeiten für Operatoren

Die ursprünglich bestätigten fehlenden lokalen Verweise und veralteten Ziele wurden
über die PRs der jeweils zuständigen Module repariert oder entfernt. Ersatzlinks wurden
überprüft, nicht erraten. Zugriffsbeschränkte/bedingte Ziele bleiben
ausdrücklich ungeprüft. Die Nachweise für den begrenzten Lint-Lauf sind keine Aussage, dass das gesamte Repository fehlerfrei ist: Beibehaltene Formatierungsbefunde, insbesondere lange Zeilen in den Modulen 01
04 und/02/einigen fortgeschrittenen Inhalten, werden in den einzelnen PRs offengelegt. Eine vollständige
Markdown-Link-Prüfung vor dem Merge löste
818 lokale Verweise **in** Dokumenten auf **174
Von**. 449 externen Zielen **lieferten Ergebnisse; acht bleiben**, **441** ungeprüft aufgrund abgewiesener
bedingter Antworten, Netzwerk-Zeitüberschreitungen oder zweier/GitHub-Seiten zur sozialen Navigation, die für anonyme Nutzer HTTP 404 zurückgaben. Anker, rohes HTML,
Laufzeit-URLs und das Verhalten der angemeldeten Benutzeroberfläche wurden nicht zertifiziert. Ein separater Nur-lokale-Prüflauf
über die englischsprachigen Dokumente bei dieser Aktualisierung
außerhalb (und `translations/` ergab
`translated_images/`) 1.520 lokale Dateiverweise **in** 175 Dokumenten **und kein tatsächlich fehlendes Ziel; der einzige markierte Eintrag ist ein falsch positiver Treffer für einen Code-Fence in**
. Es wurde eine andere
Zählmethode als für die oben genannten historischen Zahlen verwendet, daher sind die beiden Mengen nicht `03-GettingStarted/10-advanced/README.md`vergleichbar. Außerdem wurden externe Links nicht erneut geprüft; sie bleiben
UNGEPRÜFT
im zusammengeführten Stand. **Jede geänderte englische Markdown-Quelldatei muss nach der Prüfung neu übersetzt werden. In jeder**
PR für ein Modul und für die Einsteiger-Lernstrecke sind die genauen Quellpfade aufgeführt; die eingeschränkte

Abschluss-
PR enthält die Gesamtheit der Migrations-PRs. Diese
Aktualisierung ändert außerdem `retranslation-paths.json` und
Bearbeiten Sie generierte Übersetzungen nicht von Hand. Zum Zeitpunkt des `README.md`, `changelog.md` Commits `REMEDIATION_REPORT.md`.
, hat kein Commit `main` Änderungen an `5fea3b7`vorgenommen
seit dem 2. Dezember 2026, sodass die übersetzten Kopien hinter `translations/` den zusammengeführten englischen Änderungen zurückliegen. Nur
wird unter `samples-ci.yml` nachverfolgt; der Übersetzungsworkflow, der
`.github/workflows/`referenziert, `AGENTS.md` ist in diesem Checkout nicht vorhanden. Maintainer müssen den verwendeten
Co-op-Translator-Prozess bestätigen, statt anzunehmen, dass die Generierung ausgeführt wurde.
Für die verbleibenden Schritte sind ein autorisierter Maintainer oder eine genehmigte Umgebung erforderlich:

Führen Sie nach dem Merge der PRs alle paginierten Alarm-Exporte und neue

1. native Advisory-Scans erneut aus und vergleichen Sie sie mit dem obigen historischen Snapshot.
   Betrachten Sie zusammengeführte Patches nicht als geschlossene Alarme. Gleichen Sie die drei
   veralteten Einträge der Baseline ab, bevor Sie etwas verwerfen.
   Bestätigen Sie Secret Scanning, Push Protection, die Einstellungen für Sicherheitsupdates und
2. die effektive CodeQL-Abdeckung. Befolgen Sie bei sensiblen Meldungen den MSRC-Prozess.
   Schließen Sie Live-Prüfungen für Issuer
3. PKCE/CIMD, Datenbank/RLS, Modell, Cloud/Proxy, UI und/Deployment mit genehmigten Ressourcen und Zugangsdaten ab. Betrachten Sie Mocks
   oder Loopback-Fixtures nicht als diese Integrationen.
   Prüfen Sie die Einschränkungen der Upstream-SDKs und blockierte Scanner-Nachweise und verifizieren Sie die
4. vollständige Conformance-Suite, bevor Sie vollständige Conformance beanspruchen.
   Generieren Sie Übersetzungen über den gepflegten Prozess neu und bestätigen Sie, dass er
5. ausgeführt wurde, da sich die zusammengeführten englischen Änderungen noch nicht in den Übersetzungen widerspiegeln.
   Fazit

**Die Änderungen an der Migration und der Einsteiger-Lernstrecke wurden in:** zusammengeführt. Zum Zeitpunkt des
`main`lief die gehostete Sample-Validierung mit `5fea3b7`29 von 29 Jobs (und alle sechs CodeQL-) Analyseläufe
(waren erfolgreich. Die Beispiele für die Vermittlung durch das First-Party-Team haben jetzt aktuelle) funktionierende Offline-Alternativen, und verbleibende Lücken sind dokumentiert. Der aktuelle
Status des Security-Tabs wurde für diesen Bericht nicht erneut abgefragt: Die 182 offenen Alarme
im historischen Snapshot stammen aus der Zeit vor den Merges und sind keine aktuelle Zahl.
Eine vollständige Zertifizierung von Deployment, Scannern und Protokollen ist
nicht nachgewiesen. **Nicht nachgewiesen**.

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