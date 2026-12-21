# MCP-Lehrplan-Validierungsaudit

> **Historische Ausgangsbasis, 2. Dezember 2026:** Dieser Teilbericht bewahrt die
> ursprünglichen Audit-Schnappschüsse und Beispieldaten; er ist kein aktueller Migrationsstatusbericht
> oder eine Sicherheitsfreigabe. Siehe den
> [Bericht zu den Behebungsmaßnahmen](./REMEDIATION_REPORT.md) für spätere Änderungen, aktuelle
> Prüfabdeckung und verbleibende Blockaden. Dieser ergänzende Bericht wird
> separat bereitgestellt in [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> Der relative Link funktioniert erst nach Integration dieses PRs.
>
> **Korrektur, 3. Dezember 2026:** Bei der Prüfung
> des tatsächlichen Status jedes Datensatzes stellte das koordinierende Audit fest, dass beide Exporte mit 185 Datensätzen
> **184 offene Warnmeldungen** (21 kritisch, 45 hoch, 96 mittel, 22 niedrig) und eine mittlere
> Warnmeldung enthielten, die bereits am 23. Oktober, vor diesem Audit, behoben worden war. Eine unabhängige
> abfrage mit Paginierung bestätigte diese Zustände. Das Banner mit 184 Warnmeldungen war
> korrekt; 185 zurückgegebene Datensätze bedeuteten nicht 185 offene Warnmeldungen. Keine der vorgeschlagenen Patches wird als live behobene Warnmeldung
> angerechnet. Die ursprünglichen Zahlen unten bleiben als historische Angaben erhalten
> und sind keine korrigierten Gesamtzahlen für den aktuellen Stand; siehe den
> [Bericht zu den Behebungsmaßnahmen](./REMEDIATION_REPORT.md) für den abschließenden Abgleich.
> Zurückgewiesene Dependabot-
> Warnmeldungen, offene Code-Scanning-Warnmeldungen und Repository-Sicherheitshinweise ergaben jeweils
> null; diese Zahlen belegen keine Scanner-Abdeckung. Secret Scanning
> ergab HTTP 404, und die Sicherheitseinstellungen ergaben HTTP 403/404, daher bleiben diese
> als **NICHT VERIFIZIERT**. Patches in offenen PRs sind keine live behobenen Warnmeldungen.

## Zusammenfassung

**Status: teilweise; keine Sicherheitsfreigabe.** Dieses Audit ging aus von
`main` am `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` am 2. Dezember
2026. Generierte Übersetzungen und übersetzte Bilder wurden ausgeschlossen.
Die Beschreibungen der Korrekturen beziehen sich auf die vorbereiteten Pull Requests und nicht auf bereits
in `main`.

Die aktuelle Spezifikation ist weiterhin vom **2026-07-28**. Mehrere getestete Beispiele
verwenden diese Revision; acht getestete JavaScript-/TypeScript-Server handeln weiterhin
den Stand vom 25.11.2025 aus. Dabei handelt es sich um Beispiele für Legacy-Kompatibilität, nicht um Implementierungen des aktuellen Protokolls.
Implementierungen.

Beide GitHub-Schnappschüsse mit Paginierung enthalten **185 offene Dependabot-Warnmeldungen**.
Es wurden keine Warnmeldungen zurückgewiesen, keine Pull Requests zusammengeführt und keine Secrets
rotiert. Secret Scanning war nicht zugänglich; eine leere Antwort zu Code-Scanning-Warnmeldungen
belegt nicht, dass CodeQL das Repository abdeckt.

| Schweregrad | Live vorher | Live nachher | Lokal neu außerhalb des ursprünglichen Bereichs | Im geprüften main bereits behoben | Lokal weiterhin betroffen oder nicht aktualisiert |
|---|---:|---:|---:|---:|---:|
| Kritisch | 21 | 21 | 4 | 2 | 15 |
| Hoch | 45 | 45 | 36 | 0 | 9 |
| Mittel | 97 | 97 | 89 | 1 | 7 |
| Niedrig | 22 | 22 | 20 | 0 | 2 |
| Gesamt | 185 | 185 | 149 | 3 | 33 |

Dies sind **Anzahlen einzelner Warnmeldungen**, und keine eindeutigen Schwachstellen. Lokale
Bereichsvergleiche sind keine GitHub-Behebungen, kein neuer umfassender Advisory-Scan
und kein Nachweis der Ausnutzbarkeit. Die GitHub-Zahlen bleiben unverändert, bis
Maintainer geeignete Änderungen zusammenführen und GitHub die Warnmeldungen neu berechnet.

Der zugriffsbeschränkte Begleitbericht enthält das Warnmeldungsregister mit 185 Zeilen, ursprüngliche
und abschließende Versionsvergleiche, Advisory-Kennungen, Korrekturgruppen, einzelne
Blockaden und das vollständige Inventar. Unverarbeitete authentifizierte Warnmeldungs-Exporte und
redigierte Kandidaten aus dem Secret Scan werden absichtlich **nicht in diesem öffentlichen
Repository committet**, gemäß [SECURITY.md](./SECURITY.md).
Der Begleitbericht und die Befehlsnachweise werden zusammen mit der Auditsitzung aufbewahrt.

## Ausgangsbasis

Offizielle Quellen wurden geprüft am **02.12.2026 UTC**. Eine Paketversion ist keine
Protokollversion, und eine Release-Ankündigung belegt nicht, dass ein Beispiel erstellt werden kann.

| Komponente | Zuletzt beobachtete stabile Version | Quelle und Einordnung |
|---|---|---|
| MCP-Spezifikation | 2026-07-28 | [Spezifikation](https://modelcontextprotocol.io/specification), [Release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Der vollständige paginierte Release-Verlauf enthielt kein neueres Release oder RC; 2026-07-28-RC liegt vor dem finalen Release. |
| Python `mcp` | 2.3.0 | [Offizielles Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 oder höher. |
| TypeScript-SDK, aufgeteilt | 2.4.0 | [Offizielles Release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core und server-legacy sind separate Pakete. Das Release des Node-Adapters ist 2.1.2. |
| Monolithisches TypeScript-SDK `@modelcontextprotocol/sdk` | 1.32.2 | [Offizielles Release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Installieren Sie kein nicht existentes monolithisches SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Offizielles Release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Die Laufzeitausführung ist hier weiterhin nicht verifiziert. |
| Java-SDK | 2.2.0 | [Offizielles Release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Offizielles Release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI und das zugrunde liegende Java-SDK haben unterschiedliche Versionsnummern. |
| Rust `rmcp` | 3.12.1 | [Offizielles Release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nicht vorhanden | In den geprüften englischsprachigen Modulen wurden keine nachverfolgten Go-Abhängigkeitsmanifeste gefunden. |
| MCP Inspector | Release 2.17.0 | [Offizielles Release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Der konfigurierte npm-Spiegel meldete 2.16.0; die Übereinstimmung der Veröffentlichungen und die Ausführung von Inspector 2.17.0 sind **NICHT VERIFIZIERT**. |
| Autorisierung | 2026-07-28 | [Offizielle Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Bewährte Sicherheitspraktiken | 2026-07-28 | [Offizielle Sicherheitshinweise](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Warnmeldungsregister

Das zugriffsbeschränkte Register enthält eine Zeile für jede Live-Warnmeldung, einschließlich Quelle,
Nummer, GHSA/CVE, Schweregrad und angegebenem CVSS-Wert, Paket, Ökosystem, Manifest,
Modul, betroffenem Bereich, gepatchter Version, Abhängigkeitsbeziehung und Geltungsbereich,
Dependabot-PR, Alter in UTC-Tagen, Ausgangsversionen, abschließenden Versionen und Status.
Fehlende Felder sind als **NICHT VERIFIZIERT**, gekennzeichnet und wurden nicht abgeleitet.

Der Export umfasst alle Seiten der offenen und zurückgewiesenen Dependabot-Warnmeldungen, offenen
Code-Scanning-Warnmeldungen und Repository-Sicherheitshinweise. Beide Schnappschüsse ergaben:

| Quelle | Beobachtetes Ergebnis |
|---|---|
| Offene Dependabot-Warnmeldungen | 185: 179 npm, 2 pip, 4 Rust |
| Zurückgewiesene Dependabot-Warnmeldungen | 0 |
| Offene Code-Scanning-Warnmeldungen | 0; Aktivierung des Scanners und Sprachabdeckung nicht verifiziert |
| Offene Secret-Scanning-Warnmeldungen | **NICHT VERIFIZIERT: HTTP 404**, deaktiviert oder nicht zugänglich |
| Repository-Sicherheitshinweise | 0 |
| Offene Dependabot-PRs | 0; keine Dependabot-PRs zum Prüfen oder Zusammenführen |

Drei Live-Warnmeldungen sind im Vergleich zu den geprüften `main` Lockdateien veraltet. Der
zugriffsbeschränkte Anhang dokumentiert die genauen Nachweise und empfiehlt eine Neuberechnung, bevor
eine Zurückweisung erwogen wird. Sie werden diesen Korrekturen nicht `inaccurate` angerechnet.
Für die anderen ungelösten Gruppen sind eine zuständige Rolle, eine konkrete Blockade und
eine vorläufige Abhilfe benannt; das Repository hat keine einzelne verantwortliche Person zugewiesen.

### Vorbereitete Pull Requests

| Umfang | Pull Request | Neu behobene ursprüngliche einzelne Warnmeldungen | Einschränkungen |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Alle 12 Authentifizierungstests bestehen; dies ist keine Aussage, dass npm audit ohne Befunde ist. |
| Modul 03 npm und Rechner | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Zwei Platzhalter-Testbefehle schlagen fehl; eine saubere Installation von basic-host ist blockiert; die Migration vom Legacy-SDK ist unvollständig. |
| Sperrdateien für Modul 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Zwei bereits gepatchte verwaiste Sperrdateieinträge wurden ebenfalls entfernt; externe Git-/Desktop-Aktionen wurden nicht ausgeführt. |

Es wurde die native Auflösung des Paketmanagers verwendet. Bestehende SHA512-Integritätswerte
wurden für unveränderte npm-Artefakte beibehalten. Python-Sperrdateien bewahren ihre ursprünglichen
öffentlichen Artefakt-URLs und Hashes; ihre Abhängigkeitsgraphen stimmen mit der nativen `uv`
Neugenerierung überein. Es wurden absichtlich keine spiegelspezifischen Registry-URLs eingeführt.
Modul 04 hat keine Nettoänderung der Abhängigkeiten: Das versuchte Update hat
die verbleibenden Warnmeldungen nicht behoben.

## Inventar

Das statische Inventar umfasst **77 Kandidaten für Beispiel-/Laborstammverzeichnisse** und **46
Abhängigkeitsmanifeste** in den Modulen 00 bis 12. Einige Verzeichnisse sind übergeordnete
Lektionen oder Labore mit eingebettetem Code; dies bedeutet nicht, dass es 77 unabhängig ausführbare
Anwendungen gibt oder jeder abgegrenzte Codeausschnitt vollständig erfasst wurde.

<!-- audit:inventory-summary -->

| Erkannter Typ | Kandidatenstammverzeichnisse |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/eingebettete Codeausschnitte | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Das zugriffsbeschränkte Inventar enthält die angeforderten Felder pro Stammverzeichnis: Modul, Pfad,
Sprache, deklarierte Laufzeitumgebung, Deklaration des MCP-SDK und, sofern
verfügbar, aufgelöste Version, erwähnte und beobachtete Protokollversionen, Transportsignale, Status der
Autorisierungsprüfung, Erkennung von Tests, Prüfung der README-/Ausführungsschritte und Warnmeldungszahlen
nach Schweregrad. Schlüsselworttreffer sind ausdrücklich kein Nachweis für korrekte Autorisierung
oder korrektes Transportverhalten.

### Versionsfixierungen und Kompatibilitätsentscheidungen

- Die aktuellen modularen TypeScript-Pakete im Authentifizierungsbeispiel werden mit SDK 2.4.0 aufgelöst;
  die Versionsbereiche im Manifest sind mit dieser stabilen Versionsreihe kompatibel.
- Getestete Beispiele mit dem monolithischen SDK 1.x bleiben Legacy-Beispiele. Ihre Kennzeichnungen sollten bestehen bleiben, bis
  Imports, APIs, Manifeste, Clients und Protokollprüfungen gemeinsam migriert sind; ein
  erfolgreicher TypeScript-Build allein reicht nicht aus.
- Die Python- `<2` Obergrenze der Fallstudie schützt die Kompatibilität mit Chainlit/und Semantic Kernel.
  Eine neue eingeschränkte Auflösung war erfolgreich `pip-audit`. Die Obergrenze ohne Prüfung
  der Integration zu entfernen ist **NICHT VERIFIZIERT**.
- Rust- `rmcp` Deklarationen mit Version 2.1.0 liegen hinter der stabilen Version 3.12.1 zurück. Java-Beispiele mit Spring
  AI 2.0.2 liegen hinter Version 2.1.0 zurück. Kompatibilität und Behebung unter diesen Einschränkungen
  erfordern die fehlenden Toolchains; es wurde kein ungetestetes Major-Upgrade vorgenommen.
- C-# Deklarationen mit Version 2.4.0 entsprechen der beobachteten SDK-Ausgangsbasis, aber das Wiederherstellen der Pakete,
  Builds, Tests und Protokollausführung bleiben **NICHT VERIFIZIERT**.
- Die Inspector-Abhängigkeiten enthalten ältere und vorab veröffentlichte SDK-Komponenten. Die
  Abweichung beim Spiegel verhindert die Aussage, dass die neueste Inspector-Version installiert wurde.

Der zugriffsbeschränkte Anhang enthält den Index der Versionsfixierungen pro Quellzeile und die Entscheidungen.
Erwähnungen im Fließtext werden nicht automatisch als verbindliche Abhängigkeitsobergrenzen behandelt.

## Konformität mit der Spezifikation

Die folgenden Bewertungen gelten für die **zitierten Nachweise**, und nicht für jedes Vorkommen im
Repository. Korrekte Dokumentation ist nicht gleichbedeutend mit Laufzeitkonformität.

<!-- audit:conformance -->

| Anforderung | Bewertung | Datei-/Zeilennachweis | Einordnung |
|---|---|---|---|
| Zustandsloser Kern und Metadaten der Anfrage | Im Leitfaden korrekt; Legacy-Code bleibt bestehen | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sieben moderne Python-Discovery-Prüfungen bestanden; acht getestete JS-/TS-Ziele verwenden weiterhin den Legacy-Handshake. |
| Discovery und Versionsfehler | Im Leitfaden und in der getesteten modernen Teilmenge korrekt | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sieben Ziele wiesen eine nicht unterstützte Version mit -32022 zurück. |
| Routing-Header und entferntes GET-/Fortsetzbarkeit | Im Leitfaden korrekt; andere HTTP-Beispiele NICHT VERIFIZIERT | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | HTTP-Tests der Authentifizierung bestanden; keine Konformitätsprüfung für HTTP im gesamten Repository. |
| MRTR-Eingabeanfragen und -Antworten | Falsches Beispiel korrigiert | `01-CoreConcepts/mcp-2026-07-28.md:106` | Das Beispiel verwendet jetzt die Methode/params und ein Objektschema; InputRequiredResult wurde anhand der MCP-2.3.0-Typen validiert. |
| Erforderlicher resultType | Fehlende Erläuterung ergänzt; getestete Teilmenge korrekt | `01-CoreConcepts/mcp-2026-07-28.md:135` | Alle beobachteten erfolgreichen modernen Smoke-Test-Antworten enthalten complete. |
| Entfernte Methoden ping und logging/setLevel | Fehlende Erläuterung ergänzt | `01-CoreConcepts/mcp-2026-07-28.md:151` | Pro Anfrage festgelegte Protokollierungsebene dokumentiert; das Fehlen dieser Methoden wurde nicht umfassend getestet. |
| Tasks und Erweiterungen | Im Leitfaden korrekt; Kennzeichnungen im Studienleitfaden korrigiert | `01-CoreConcepts/mcp-2026-07-28.md:170` | Experimentelle Tasks-Integrationen wurden nicht vollständig ausgeführt. |
| Cache-Felder und deterministische Listen | Unvollständige Erläuterung korrigiert; getestete Teilmenge überprüft | `01-CoreConcepts/mcp-2026-07-28.md:144` | Moderne cachefähige Smoke-Test-Antworten untersucht; wiederholte Tool-Listen behielten innerhalb jedes Prozesses ihre Reihenfolge bei. |
| Fehler -32602 bei fehlender Ressource | Im Leitfaden korrekt; Abdeckung von Laufzeitfehlern NICHT VERIFIZIERT | `01-CoreConcepts/mcp-2026-07-28.md:225` | Es wird nicht behauptet, dass der Zweig für fehlende Ressourcen bei jedem Server ausgeführt wurde. |
| 3.14 Sampling | Korrekte Deprecation-Mitteilung und Ersatz | `03-GettingStarted/14-sampling/README.md:4` | Auf dem Provider basierende Ersatzaufrufe sind ohne Anmeldedaten NICHT VERIFIZIERT. |
| 5.4 Roots | Korrekte Deprecation-Mitteilung und Ersatz | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots sind ausdrücklich kein Zugriffskontrollmechanismus. |
| 5.6 Sampling | Korrekte Deprecation-Mitteilung und Ersatz | `05-AdvancedTopics/mcp-sampling/README.md:4` | Optimierung/Provider-Beispiele wurden nicht vollständig ausgeführt. |
| Explizite Handles für Aufrufe über mehrere Aufrufe hinweg | Im Leitfaden korrekt; Klarstellung zur Autorisierung ergänzt | `01-CoreConcepts/mcp-2026-07-28.md:93` | Bindung an den Aufrufer, Autorisierung pro Vorgang, Ablauf und Widerruf dokumentiert. |
| Host/Client/Server/Modellterminologie | In den geprüften Kerndefinitionen korrekt; globale Überprüfung NICHT VERIFIZIERT | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Ein Host erstellt Client-Komponenten; die Modellabsicht allein stellt keine MCP-Transportimplementierung dar. |

<!-- /audit:conformance -->

Sieben Python-Ziele akzeptierten am 2026-07-28 die Erkennung und lehnten eine nicht unterstützte
Version mit `-32022`ab; acht JavaScript-/TypeScript-Ziele handelten stattdessen die ältere
Entsprechung aus. Wiederholte `tools/list` Anfragen hatten innerhalb
jedes getesteten Prozesses eine stabile Reihenfolge. Dies belegt weder eine Reihenfolge über mehrere Instanzen hinweg noch alle
Szenarien der Conformance-Suite.

## Stichprobenergebnisse

**BESTANDEN** unten bedeutet, dass die bezeichnete Prüfung bestanden wurde, nicht, dass jedes angeforderte
End-to-End-Szenario bestanden wurde. **BEHOBEN** kennzeichnet einen reproduzierten und korrigierten
Fehler. **FEHLGESCHLAGEN** bedeutet, dass eine ausgeführte Prüfung fehlgeschlagen ist. **BLOCKIERT** bedeutet, dass die erforderliche
Abdeckung unvollständig ist. Es folgt die vollständige Matrix pro Root.

<!-- audit:sample-results -->

| Root | Ausgeführte Prüfungen | Status | Einschränkung |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-Bundle BESTANDEN | BLOCKIERT | Build- und/Installationsprüfungen bestanden; vollständige Abdeckung der Beispiel-/Integration ist weiterhin unvollständig |
| `03-GettingStarted/01-first-server/solution/dotnet` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/01-first-server/solution/java` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/01-first-server/solution/python` | stdio BESTANDEN (2026-07-28) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/01-first-server/solution/rust` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/02-client` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/02-client/solution/dotnet` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/02-client/solution/java` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/02-client/solution/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/02-client/solution/rust` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/02-client/solution/server` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/02-client/solution/typescript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/03-llm-client/solution/java` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/03-llm-client/solution/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/03-llm-client/solution/rust` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio BESTANDEN (2026-07-28) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/06-http-streaming/solution/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/10-advanced/code/python` | stdio BESTANDEN (2026-07-28) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `03-GettingStarted/10-advanced/code/typescript` | npm-Bundle FEHLGESCHLAGEN | FEHLGESCHLAGEN | Build bestanden; der deklarierte Test ist ein fehlschlagender Platzhalter |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-Bundle BESTANDEN | BLOCKIERT | Build- und/Installationsprüfungen bestanden; vollständige Abdeckung der Beispiel-/Integration ist weiterhin unvollständig |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-Bundle BESTANDEN | BLOCKIERT | Build- und/Installationsprüfungen bestanden; vollständige Abdeckung der Beispiel-/Integration ist weiterhin unvollständig |
| `03-GettingStarted/11-simple-auth/solution/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-Bundle BESTANDEN | BLOCKIERT | Build- und/Installationsprüfungen bestanden; vollständige Abdeckung der Beispiel-/Integration ist weiterhin unvollständig |
| `03-GettingStarted/14-sampling/code/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/14-sampling/solution/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-Bundle FEHLGESCHLAGEN | FEHLGESCHLAGEN | Build bestanden; der deklarierte Test ist ein fehlschlagender Platzhalter |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-Bundle FEHLGESCHLAGEN | BLOCKIERT | Saubere Installation durch nicht verfügbares erforderliches Mirror-Artefakt blockiert |
| `03-GettingStarted/samples/csharp/src` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/samples/java/calculator` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/samples/javascript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BEHOBEN | Reproduzierter Fehler im stdout-Protokoll korrigiert; Regressionstests für Arithmetik und Division durch null bestanden |
| `03-GettingStarted/samples/python` | stdio BESTANDEN (2026-07-28); 2 pytest-Tests und direkte Protokoll-/Funktionsprüfungen BESTANDEN | BESTANDEN | stdio-Prüfungen des Rechners bestanden; keine allgemeine Conformance-Zertifizierung |
| `03-GettingStarted/samples/rust` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `03-GettingStarted/samples/typescript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BEHOBEN | Reproduzierter Fehler im stdout-Protokoll korrigiert; Regressionstests für Arithmetik und Division durch null bestanden |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `04-PracticalImplementation/samples/java/containerapp` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `04-PracticalImplementation/samples/javascript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `04-PracticalImplementation/samples/python` | stdio BESTANDEN (2026-07-28) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `04-PracticalImplementation/samples/typescript` | npm-Bundle BESTANDEN; stdio BESTANDEN (2025-11-25) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `05-AdvancedTopics` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `05-AdvancedTopics/mcp-oauth2-demo` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `05-AdvancedTopics/web-search-mcp` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-Fälle BESTANDEN | BESTANDEN | Dokumentierte lokale Zuverlässigkeitsprüfung ausgeführt; keine Integration mit gehosteten Diensten behauptet |
| `09-CaseStudy/docs-mcp/solution/python` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio BESTANDEN (2026-07-28) | BLOCKIERT | stdio-Smoke-Test bestanden; keine vollständige README-/Cloud-/HTTP-Validierung |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-Bundle BESTANDEN | BLOCKIERT | Build- und/Installationsprüfungen bestanden; vollständige Abdeckung der Beispiel-/Integration ist weiterhin unvollständig |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKIERT (2026-07-28) | BLOCKIERT | Erkennung und/Mock-Wetterprüfung bestanden; externe Git- und VS-Code-Tools wurden absichtlich nicht aufgerufen |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-Bundle BESTANDEN | BLOCKIERT | Build- und/Installationsprüfungen bestanden; vollständige Abdeckung der Beispiel-/Integration ist weiterhin unvollständig |
| `11-MCPServerHandsOnLabs/00-Introduction` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `11-MCPServerHandsOnLabs/01-Architecture` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `11-MCPServerHandsOnLabs/02-Security` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `11-MCPServerHandsOnLabs/03-Setup` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `11-MCPServerHandsOnLabs/04-Database` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Laufzeit NICHT VERIFIZIERT; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche Einrichtung ausschließlich anhand der README, Laufzeit-/Toolaufrufe oder Integrationen nicht vollständig geprüft |
| `11-MCPServerHandsOnLabs/06-Tools` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |
| `11-MCPServerHandsOnLabs/08-Testing` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |
| `11-MCPServerHandsOnLabs/09-VS-Code` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |
| `11-MCPServerHandsOnLabs/10-Deployment` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |
| `11-MCPServerHandsOnLabs/11-Monitoring` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | UNVERIFIZIERTE Laufzeit; nur statische Bestandsaufnahme | BLOCKIERT | Erforderliche saubere README-only-Einrichtung, Laufzeit/Werkzeugaufrufe oder Integrationen nicht vollständig getestet |

<!-- /audit:sample-results -->

### Befehle und beobachtete Ausgabe

| Prüfung | Befehle | Beobachtete Nachweise |
|---|---|---|
| npm-Projektprüfungen | In jedem der 17 Projekte: `npm ci --ignore-scripts --no-audit --no-fund`, deklarierter Build, deklarierte Tests, sofern vorhanden | 14 Befehlspakete bestanden, 3 fehlgeschlagen. Die meisten Projekte haben keine Tests. Lifecycle-Skripte wurden absichtlich deaktiviert; daher wurden nicht wortwörtlich alle README-Einrichtungsverfahren ausgeführt. |
| Rechner-Regressionstest | JavaScript `npm test`; TypeScript `npm test` Builds und führt anschließend den gemeinsamen Test aus | Beide bestanden. Vor der Korrektur führte Text in der Startausgabe dazu, dass das JSON-Parsing fehlschlug. Alle vier Rechenwerkzeuge und die Division durch null werden geprüft. |
| TypeScript-Authentifizierung | `npm run build` und `npm test` | Build und 12 Tests bestanden. Die Anmeldung über einen externen Autorisierungsanbieter wurde nicht getestet. |
| Python-Rechner | `python -m pytest -q`; bestehende `test_calculator.py` | Zwei pytest-Tests und direkte Protokoll/Funktionsprüfungen bestanden. |
| Zuverlässigkeits-Sidecar | `python -m unittest discover` in seinem Beispielverzeichnis | Sechs Tests bestanden, darunter Fälle für fehlgeschlagene/Neustarts/und Nebenläufigkeit. |
| Stdio-Protokoll-Smoke-Test | Sitzungslokal `smoke-stdio.py` startet jeden Server und sendet JSON-RPC | 14 BESTANDEN, 1 BLOCKIERT. Discovery oder Legacy-Initialisierung, wiederholte Tool-Auflistung, geprüfte sichere Tool-Aufrufe, verfügbare Ressourcen/Vorlagen und Prompts wurden getestet. Die erforderlichen modernen `resultType` und Cache-Felder wurden geprüft. |
| Python-Syntax | Alle erfassten englischen Python-Dateien mit `ast.parse` | parsen: 39 Dateien geparst. Dies belegt keine korrekte Laufzeitfunktion. |
| Lab-Sperrdateien wiederherstellen | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Beide endgültigen kanonischen Sperrdateien wiederhergestellt; je 38 Pakete. Die Smoke-Tests verwendeten genau diese Lab-Umgebungen. |

Die fortgeschrittenen TypeScript- und MCP-Apps-my-app-Projekte lassen sich erstellen, aber ihre deklarierten
Testskripte sind fehlschlagende Platzhalter. Basic-host kann die saubere
Installation nicht abschließen, da der konfigurierte Spiegelserver für ein erforderliches Artefakt 404 zurückgibt.
Diese Fehler dürfen nicht stillschweigend entfernt werden; die Beispiele dürfen nicht als vollständig getestet bezeichnet werden.

Node 24.23.0 und Python 3.13.14 wurden in isolierten Audit-Werkzeugen verwendet. Auf dem Host
war eine .NET-Laufzeitumgebung, aber kein .NET SDK vorhanden; ebenso fehlten eine Java/Maven- oder Rust/Cargo-Toolchain.
Diese Builds, Tests, nativen Scanner und Live-Protokollprüfungen sind **NICHT VERIFIZIERT**.
Auf dem gemeinsam genutzten Rechner wurden keine globalen Laufzeitänderungen vorgenommen.

Cloudgestützter Code, Einstellung von Modellen/Bereitstellungsverfügbarkeit, Azure
Konfiguration, Live-OAuth-Anbieter-Flows, Datenbank-RLS-Isolierung, VS-Code
Interaktion und HTTP-Verhalten außerhalb der Authentifizierungstests bleiben **NICHT VERIFIZIERT**.
Es wurden keine Anmeldedaten bereitgestellt. Bereitstellungsaliase dürfen nicht als
kanonische Modell-IDs angenommen werden. Nicht jedes README-Beispiel wurde kompiliert oder mit
seiner Implementierung verglichen, und fehlende Smoke-Tests wurden nicht in allen Labs ergänzt.

## Sicherheitsbefunde

### Inhaltsprüfung

Der [Sicherheitsleitfaden der Quelle](./02-Security/mcp-security-best-practices.md)
behandelt bereits die Validierung der Token-Zielgruppe, kein Passthrough, an den Aufrufer gebundene Handles,
das Prinzip der geringsten Berechtigungen, Eingabegrenzen, Änderungen an Tool-Definitionen und Proxy-Einwilligung.
Das [Authentifizierungsbeispiel](./02-Security/samples/cimd-dcr-auth/README.md) unterscheidet
die Validierung durch den Ressourcenserver von den Zuständigkeiten des/Autorisierungsservers,
bevorzugt CIMD, dokumentiert PKCE- und SSRF-Kontrollen und enthält getestete JWT- und
Scope-Tests. Diese Beobachtungen stellen keine vollständige Prüfung jedes Sicherheitsbeispiels dar.

<!-- audit:security-coverage -->

| Thema | Bewertung | Datei/Zeilenbelege |
|---|---|---|
| OAuth 2.1 / PKCE | In der Authentifizierungseinrichtung vorhanden; Live-Anbieter-Flow NICHT VERIFIZIERT | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadaten geschützter Ressourcen und Ressourcenindikatoren | In den Authentifizierungsanleitungen vorhanden; Interoperabilität zwischen Anbietern NICHT VERIFIZIERT | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Zielgruppenvalidierung / kein Passthrough | Vorhanden; JWT-/Scope-Tests im Authentifizierungsbeispiel bestanden | `02-Security/mcp-security-best-practices.md:42` |
| RFC-9207-Ausstellervalidierung | Bedingte Regel für fehlenden Aussteller korrigiert; Client-Browser-Flow NICHT VERIFIZIERT | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD bevorzugt / DCR veraltet | Vorhanden; Klassifizierung des Mechanismus getestet | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused Deputy | Vorhanden; vollständige Proxy-Implementierung NICHT VERIFIZIERT | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Als Zuständigkeit des Autorisierungsservers dokumentiert; Umfang der Implementierung NICHT VERIFIZIERT | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Sitzungs- und Handle-Übernahme | Für Handles vorhanden; sämtliche beibehaltenen Legacy-Sitzungen NICHT VERIFIZIERT | `02-Security/mcp-security-best-practices.md:56` |
| Prompt Injection, Poisoning und Rug Pulls | Grenzen/Kontrollen für Metadatenänderungen vorhanden; Wirksamkeit NICHT VERIFIZIERT | `02-Security/mcp-security-best-practices.md:76` |
| Geringste Berechtigungen und Eingabevalidierung | Vorhanden; kein Beleg dafür, dass jedes eingebettete Beispiel sie durchsetzt | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-Rebinding | In allen HTTP-Beispielen NICHT VERIFIZIERT | `03-GettingStarted/11-simple-auth/README.md:235` |
| Umgang mit Geheimnissen und Token-/Protokollierung personenbezogener Daten | Teilweise Scanner-Abdeckung; Verlauf und alle Protokollierungspfade NICHT VERIFIZIERT | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID und Datenbank-RLS | Ausgewählte Texte geprüft; Mandantenisolierung und Live-Identitäts-Flow NICHT VERIFIZIERT | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Der korrigierte Lehrtext erläutert die bedingte Ablehnung bei fehlendem-`iss` Ablehnung,
integritätsgeschützten MRTR-Zustand und Autorisierung bei jedem Handle-Vorgang.
Die Datenbank, das fortgeschrittene OAuth-Beispiel, Entra ID und andere umfangreiche eingebettete Beispiele
müssen noch zur Laufzeit und Zeile für Zeile semantisch geprüft werden. Es wird nicht behauptet, dass
die gesamte Autorisierung, Shell-, SQL-, Dateipfad-, Origin-, Token-Protokollierungs- oder PII-Behandlung
sicher ist.

### Abdeckung der Codeprüfung

Der in dieser Umgebung verfügbare Helfer für Sicherheitsprüfungen akzeptierte nur geänderte
Dateien und lehnte eine Prüfung des Ausgangsbestands ab, als der anfängliche Diff leer war. Daher ist
seine Antwort auf den leeren Diff **keine** Sicherheitslückenbewertung des Ausgangsbestands.
Hier wird keine unabhängig bestätigte neue Sicherheitslücke im Quellcode des Ausgangsbestands behauptet.

| # | Schweregrad | Datei | Zeilen | Schwachstelle | Konfidenz |
|---|----------|------|-------|---------------|------------|

Eine leere Tabelle dokumentiert **eine unvollständige Prüfung des Ausgangsbestands,**, nicht ein risikofreies Repository.
Bekannte Abhängigkeitswarnungen sind vollständig im eingeschränkten Warnungsregister aufgeführt.
Potenziell sensible Befunde im Quellcode müssen über MSRC gemeldet werden, nicht über öffentliche Issues.

### Abhängigkeits- und Geheimnisscanner

| Scanner | Ergebnis | Abdeckungsgrenzen |
|---|---|---|
| `npm audit --package-lock-only --json` | Für alle 17 npm-Manifeste versucht; größtenteils durch HTTP 429 beim konfigurierten Audit-Dienst blockiert | Ein später erfolgreiches Audit des Authentifizierungsprojekts meldet weiterhin eine bekannte, ungelöste Warnung. Direkter Zugriff auf die Registry scheiterte an TLS. Ein Fehlschlag bedeutet nicht null Schwachstellen; die Abdeckung neuer Warnungen bleibt unverifiziert. |
| `pip-audit` | Keine bekannten Schwachstellen in allen fünf Python-Manifest-/Auflösungszielen geprüft | Rechnerumgebung, fortgeschrittene Requirements, eingeschränkte Requirements der Fallstudie und beide exakt fixierten Lab-Umgebungen. Das anfangs veraltete pip der Werkzeuge wurde innerhalb der isolierten Umgebung aktualisiert und erneut geprüft. Dabei handelt es sich, wie angegeben, um neue Auflösungen oder Prüfungen exakt fixierter Umgebungen, nicht um einen Scan aller historischen Sperrdateien. |
| Nativer NuGet-Scan | **NICHT VERIFIZIERT** | `dotnet list package --vulnerable --include-transitive` erfordert das nicht vorhandene SDK. |
| OWASP Dependency-Check | **NICHT VERIFIZIERT** | Java-/Maven-Werkzeuge fehlen. |
| `cargo audit` | **NICHT VERIFIZIERT** | Rust-/Cargo-Werkzeuge fehlen. Vier Rust-Warnungen sind weiterhin dokumentiert. |
| `govulncheck` | Nicht zutreffend | Keine Go-Manifeste gefunden. |
| Gitleaks 8.30.1 | Drei redigierte Kandidaten im Arbeitsverzeichnis | Die vertrauliche Triage identifizierte eine nicht geheime Shell-Substitution und zwei abgelaufene JWTs aus der Dokumentation. Signaturgültigkeit und aktuelle Akzeptanz dieser Tokens sind weiterhin unverifiziert; keines wurde als aktive Zugangsdaten bestätigt. Generierte Übersetzungen, Abhängigkeiten und Builds wurden ausgeschlossen. Der Git-Verlauf wurde nicht gescannt. |

Über das Live-Register hinaus wurde keine neue Anwendungswarnung bestätigt
durch die abgeschlossenen ergänzenden Scans. Die unvollständigen nativen Scans bedeuten, dass dies kein
Beleg dafür ist, dass GitHub alle Probleme gefunden hat. Falls ein Kandidat echte Zugangsdaten enthält, ist er als kompromittiert zu behandeln:
Der Eigentümer muss sie unverzüglich rotieren und über eine Umschreibung des Verlaufs
entscheiden. Token-Werte dürfen nicht in Issues, PRs oder diesen Bericht kopiert werden.

### Sicherheitseinstellungen des Repositorys

Die Einstellungen wurden nur geprüft; es wurden keine Änderungen vorgenommen.

| Einstellung | Beobachtung | Empfohlene Maßnahme |
|---|---|---|
| Dependabot-Warnungen | Lesender Zugriff auf 185 aktive Warnungen möglich; Einstellungsendpunkt HTTP 404 | Ein Administrator sollte die Einstellungen bestätigen und nach Merges eine Neuberechnung zulassen. |
| Sicherheitsupdates | **NICHT VERIFIZIERT: HTTP 404** | Bestätigung durch Administrator erforderlich; keine offenen Dependabot-PRs sind kein Beleg dafür, dass Updates deaktiviert sind. |
| Versionsupdates | Keine erfassten `.github/dependabot.yml` oder `.yaml` gefunden | Nach Prüfung durch die Maintainer Abdeckung für alle Manifestverzeichnisse und Ökosysteme hinzufügen. |
| CodeQL-Standardeinrichtung/Sprachen | **NICHT VERIFIZIERT: HTTP 403**, Autorisierung durch Administrator erforderlich; kein erfasster CodeQL-Workflow gefunden | Tatsächliche Konfiguration und Abdeckung der vorhandenen Sprachen bestätigen. |
| Geheimnisscanning/Push-Schutz | **NICHT VERIFIZIERT**: Warnungsendpunkt 404, Sicherheitseinstellungen des Repositorys fehlen in der Antwort | Der Administrator muss zwischen deaktivierten Funktionen und unzureichendem Zugriff unterscheiden. |
| Private Meldung von Sicherheitslücken | API gab ausdrücklich zurück `enabled: false` | Richtlinie mit den Maintainers abstimmen; MSRC ist der dokumentierte Meldeweg. Ohne Genehmigung keinen konkurrierenden Meldeweg aktivieren. |

## Dokumentationsprobleme

Der Linkprüfer analysierte **158 englische Markdown-Dateien**, und fand **599 lokale
Linkvorkommen** sowie **601 eindeutige externe Ziele** vor dem neuen Bericht.
Er fand 583 vorhandene lokale Pfade und 16 Vorkommen fehlender Pfade. Externe
Ergebnisse: 530 erreichbar, 34 HTTP-404-//410-Kandidaten durch GET bestätigt,
27 unverifizierte HTTP-Antworten, 9 Netzwerkfehler und 1 übersprungene beispielhafte/lokale URL.
Ein authentifizierungsabhängiger oder kontextabhängiger 404-Fehler weist möglicherweise nicht auf eine veraltete Ressource hin.

<!-- audit:links -->

| Quelle | Ziel | Befund |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Pfad fehlt (4 Vorkommen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Pfad fehlt (2 Vorkommen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Pfad fehlt (2 Vorkommen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Pfad fehlt (4 Vorkommen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Pfad fehlt (2 Vorkommen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Pfad fehlt (2 Vorkommen) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; Ersatz NICHT VERIFIZIERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; Ersatz NICHT VERIFIZIERT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; Ersatz NICHT VERIFIZIERT |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; Ersatz NICHT VERIFIZIERT |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; Ersatz NICHT VERIFIZIERT |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; Ersatz NICHT VERIFIZIERT |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; Ersatz NICHT VERIFIZIERT |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; Ersatz NICHT VERIFIZIERT |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; Ersatz NICHT VERIFIZIERT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; Ersatz NICHT VERIFIZIERT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; Ersatz NICHT VERIFIZIERT |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; Ersatz NICHT VERIFIZIERT |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; Ersatz NICHT VERIFIZIERT |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; Ersatz NICHT VERIFIZIERT |

<!-- /audit:links -->

Rohe HTML-Links, Überschriftenanker, dynamisch generierte URLs und URLs in
Beispielen in Codeblöcken wurden nicht vollständig überprüft. Die eingeschränkten Belege enthalten weiterhin
alle URL/Quellzuordnungen. Es wurde keine Ersatz-URL nur zum Verstummen einer
Prüfung geraten.

Das Root-README und der Studienleitfaden verweisen nun auf dieses Audit und unterscheiden zwischen älteren
Beispielen und der Verfügbarkeit aktueller SDKs. Das Änderungsprotokoll hält diese Korrekturen fest.
Die beiden Rechner-READMEs dokumentieren ihr tatsächliches Legacy-Protokoll, die Tests und
die Anforderungen an stderr. Andere Codeausschnitte und die vollständige Lehrplantabelle wurden nicht
vollständig mit jeder geänderten Abhängigkeit abgeglichen.

PR #1279 erhöht die TypeScript-Mindestversionen in den READMEs für den First Server, den Client und den LLM-Client
auf Node.js 20 und entspricht damit dem gesperrten Hono-Adapter, statt
Kompatibilität mit Node.js 18 zu versprechen. Alle festgelegten Node-Engine-Bereiche in diesen Projekten
akzeptieren 20.0.0; dies ist eine Metadatenprüfung, kein Testlauf unter Node.js 20.

## Priorisierte Abhilfemaßnahmen

| Priorität | Maßnahme | Zuständiges Modul/Rolle | Aufwand |
|---|---|---|---|
| Kritisch | Die drei abgegrenzten PRs prüfen und zusammenführen, dann die Warnmeldungen erneut abfragen; nicht von einer automatischen Schließung ausgehen | Maintainer der Module 02, 03 und 10 | M |
| Kritisch | Verbleibende Gruppen von Sicherheitshinweisen beheben und alle betroffenen Pfade validieren; die Blocker sind im eingeschränkten Register aufgeführt | Maintainer der Module 03, 04 und 10 sowie des Rust-Beispiels | L |
| Hoch | Kandidaten für Geheimnisse vertraulich prüfen und auf nicht zugängliche Warnmeldungen des Secret-Scannings reagieren; nur bei Identifizierung echter Zugangsdaten rotieren | Sicherheitsverantwortliche des Repositorys, Verantwortliche für Zugangsdaten | M |
| Hoch | Die grundlegende Sicherheitsprüfung der Quellen, Scans nativer Ökosysteme, HTTP-Prüfungen, Cloud-/und Datenbankprüfungen sowie saubere Installationen, die nur auf den READMEs beruhen, abschließen | Alle Verantwortlichen für Beispiele | L |
| Hoch | Beispiele mit veralteten SDKs migrieren und Regressionstests auf Protokollebene durchführen; ausdrückliche Legacy-Kennzeichnungen beibehalten, bis die Migration überprüft wurde | Module 03, 04, 09, 10 | L |
| Mittel | Fehlgeschlagene Platzhaltertests ersetzen und fehlende Smoke-Tests hinzufügen; Ausführungsnachweise für jedes Beispiel vervollständigen | Modul 03 und übrige Labs | L |
| Mittel | Drei veraltete Warnmeldungen vor einer begründeten Zurückweisung mit den Abhängigkeitsgraphen des Standardbranches abgleichen | Sicherheitsadministration des Repositorys | S |
| Mittel | Sicherheitseinstellungen bestätigen und unter Prüfung durch Maintainer eine Abdeckung für Versionsupdates hinzufügen | Administratoren des Repositorys | M |
| Niedrig | Bestätigte lokale Links reparieren und Ersatzlinks für externe 404-Kandidaten überprüfen | Module 02 bis 12 und Root-Navigation | M |
| Niedrig | Übersetzungen neu generieren, nachdem genehmigte Änderungen an den englischen Quellen zusammengeführt wurden | Verantwortliche für die Übersetzungsautomatisierung | S |

## Entscheidungen durch Menschen

- Verantwortliche für ungelöste Gruppen von Warnmeldungen und unvollständige Beispielausführungen benennen; die Rollen in diesem Bericht sind keinen namentlich genannten Personen zugeordnet.
  Die Rollen in diesem Bericht sind keinen namentlich genannten Personen zugeordnet.
- Entscheiden, ob ältere Lektionen beibehalten oder vollständig validierte SDK-Migrationen finanziert werden sollen.
- Zugriff auf nicht verfügbare, gepatchte Artefakte wiederherstellen oder nach einer Kompatibilitätsprüfung unterstützte
  Ersatzlösungen auswählen. Zertifikatsprüfungen nicht umgehen.
- Über die Zurückweisung von Warnmeldungen erst nach Prüfung der eingeschränkten Nachweise zur Anwendbarkeit entscheiden;
  hier wurden keine Warnmeldungen zurückgewiesen.
- Wenn ein Kandidat für ein Geheimnis echt ist, die Zugangsdaten rotieren und entscheiden, ob der Verlauf
  umgeschrieben werden muss. Es wurde weder eine Rotation von Zugangsdaten noch ein destruktiver Eingriff in den Verlauf versucht.
- Einen Administrator die nicht zugänglichen Scannereinstellungen prüfen lassen und entscheiden, ob
  deaktivierte private Berichterstattung gemäß der MSRC-Richtlinie beabsichtigt ist.
- Genehmigte Cloud-/und Datenbanktestumgebungen sowie Zugangsdaten über
  sichere Kanäle für die verbleibenden Live-Validierungen bereitstellen.

## Nachweise und Bewertung

Die Auditsitzung enthält mit Zeitstempel versehene Exporte der Warnmeldungen vor und/nach den Änderungen, API-Fehler,
offizielle Versionsmetadaten, Bestands- und Pin-JSON-Dateien, npm-Befehlsprotokolle,
`pip-audit` Ausgaben, genaue Ergebnisse der stdio-Anforderungsprüfungen, Linkprüfungen und einen
bereinigten Gitleaks-Bericht. Der eingeschränkte Begleitbericht verweist auf diese Artefakte,
ohne Zugangsdaten oder unveränderte authentifizierte Sicherheitsdatensätze einzuchecken.

**Aktuell gemäß der neuesten MCP-Spezifikation: teilweise. Alle Beispiele funktionsfähig:
nicht belegt. Sicher: nicht belegt.** Die Basis ist aktuell und
bestimmte Fehler in Lehr- und Rechnerbeispielen wurden behoben, aber acht beobachtete
Server verwenden weiterhin ein veraltetes Protokoll, und ein erheblicher Teil der Ausführungs-/und Sicherheitsabdeckung
ist nicht verifiziert. Die letzte Live-Abfrage weist weiterhin **185 offene Dependabot-Warnmeldungen aus:
21 kritisch, 45 hoch, 97 mittel und 22 niedrig**. Drei PRs verschieben lokal 149 ursprüngliche
Warnmeldungsinstanzen aus den jeweils gemeldeten Versionsbereichen; drei weitere Live-Warnmeldungen
waren im geprüften main bereits behoben, und 33 sind lokal weiterhin betroffen oder nicht behoben
Die Anzahl der Warnmeldungen des Secret-Scannings ist unbekannt, nicht null.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->