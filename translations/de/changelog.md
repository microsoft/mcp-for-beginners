# Änderungsprotokoll: MCP-Lehrplan für Einsteiger

Dieses Dokument dient als Übersicht über alle wesentlichen Änderungen am Model Context Protocol (MCP) Lehrplan für Einsteiger. Änderungen werden in umgekehrt chronologischer Reihenfolge dokumentiert (neueste Änderungen zuerst).

## 10. Dezember 2026

### Werkzeuge, Modellbeispiele und Abhängigkeiten aktualisieren

- Eine optionale [Übung zur lokalen Codesuche](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  mit einem wegwerfbaren Repository sowie einem Python-stdio-Client und -Server hinzugefügt. Sie
  erläutert Prozessberechtigungen, lokale Caches und die Offenlegung von Modelldaten.
- Die aktuellen Inspector-Hinweise und ausführbaren Befehle auf das gepatchte
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  aktualisiert. Die frühere Version 2.17.0 ist von einer
  [Upstream-Sicherheitsempfehlung](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  betroffen. Historische Validierungsprotokolle behalten die jeweils getesteten Versionen bei.
- Die Beispiele mit veralteten Modellen in der Foundry-Toolbox-Konfiguration
  und der [Lektion zur direkten Generierung](./05-AdvancedTopics/mcp-sampling/README.md)
  durch `gpt-5.6-sol`ersetzt. Das Generierungsbeispiel verwendet beim Responses API „reasoning
  effort“ statt „temperature“ und erläutert die Grenzen für Ausgabetokens.
- Die Abhängigkeiten von OpenAI, httpx2 und Azure Identity in betroffenen Beispielen aktualisiert.
  Modul 10 prüft jetzt die Konsistenz der Lockdatei und validiert Installationen mit `uv` gesperrten
  und `pip` Hash-Prüfung in CI.
- Die Abhängigkeit von Modul 11 auf `httpx2` festgelegt auf `2.17.1`, kompatibel mit der dokumentierten
  Python-3.13-Laufzeitumgebung, und `aiohttp`hinzugefügt, erforderlich für asynchrone Azure Identity.
- Die Links in der [C# Client-Lektion zu den](./03-GettingStarted/02-client/README.md)
  offiziellen Prompt- und Ressourcenbeispielen repariert.

## 5. Dezember 2026

### Erkenntnisse zur öffentlichen Einsatzbereitschaft angehen

- Die unveränderliche `cross-spawn` Überschreibung auf die Upstream-Version 7.1.1 aktualisiert
  und betroffene npm-Lockdateien für den
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Commit aktualisiert. Damit wird die frühere Abhilfe für Version 7.1.0 angesichts der neu veröffentlichten Sicherheitsempfehlung ersetzt;
  der datierte Migrationsvermerk bleibt unverändert.
- Nicht genehmigte Baggage-Eigenschaften vor der Weiterleitung von Provider-Anfragen entfernt
  und mehrere Client-Authentifizierungsmethoden an beiden lokalen Token-Endpunkten
  zurückgewiesen. Regressionstests für Python und TypeScript decken die Korrekturen ab.
- Die Microsoft-Vorlage für Sicherheitsmeldungen aktualisiert und lokale
  Umgebungsvarianten, verschachtelte Build-Ausgaben und pytest-Caches ignoriert, wobei
  Umgebungsvorlagen beibehalten werden.
- Drei generierte MCP-Apps-Dateien aus der Versionsverwaltung entfernt. Die
  Anleitung des Beispiels erstellt das UI-Bundle jetzt vor dem Start; der saubere Build und der
  ressourcenbasierte SDK-Test generieren die erforderliche Ausgabe erneut.
- Aktuelle Konformitätszusammenfassungen korrigiert, die CI-Nachweise des README für das Beispiel auf den neuesten Stand gebracht
  37/37-Hauptbranch-Lauf aktualisiert und zwei fehlerhafte Watch-
  und Star-Badge-Ziele ersetzt. Frühere datierte Prüfergebnisse bleiben unverändert.

### Den Konformitätsprüfpunkt für Client und/Server abschließen

- Einen ausschließlich für Loopback-Verbindungen bestimmten Python-SDK-Treiber für alle 32 erforderlichen Upstream-Client-Szenarien hinzugefügt, ohne eine Fehler-Baseline, und Wire-Protokolle je Szenario beibehalten.
  Einen ausschließlich für Loopback-Verbindungen bestimmten Python-SDK-Treiber für alle 32 erforderlichen Upstream-Client-Szenarien hinzugefügt, ohne eine Fehler-Baseline, und Wire-Protokolle je Szenario beibehalten.
- Einen negativen Client hinzugefügt, der die genau festgelegte Prüfung auf fehlende Metadaten nicht bestehen darf.
  Runner-Tests weisen fehlende Nachweise, unerwartete Erfolge und nicht zusammenhängende Fehler zurück.
- Das kanonische Python-Gateway korrigiert, das Antworten auf Abonnementanfragen puffert, und Metadaten zur Replikatidentität hinzugefügt. Vier Prüfungen bestehen jetzt; dadurch sinkt die Baseline von
  34 auf 30. Die verbleibenden Lücken sind ausdrücklich benannt und werden nicht als vollständige Konformität ausgegeben.
  34 auf 30. Die verbleibenden Lücken sind ausdrücklich benannt und werden nicht als vollständige Konformität ausgegeben.
- Die anschließende Korrektur der Loopback-Origin reduziert diese Baseline auf 29 Prüfungen,
  jeweils gekennzeichnet mit `not implemented in lesson scope`. Die separate Referenz-
  Fixture besteht 37/37 erforderliche Serverszenarien ohne Baseline; dieses
  Ergebnis zertifiziert nicht das Basket-Beispiel der Lektion.
- Die Dokumentation zum [Prüfpunkt](./.github/conformance/README.md), die Tests der
  Lektion, die Fähigkeitsmatrix und den Implementierungsbericht aktualisiert. Damit wird die
  frühere Behauptung eines reinen Server-Prüfpunkts ersetzt; die historischen Ergebnisse bleiben im Git-Verlauf erhalten.

### Datierten Nachweis zur Remote-Interoperabilität beibehalten

- Hinzugefügt: [Wire-Beobachtungen in Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  eine im Juli abgelehnte Discovery-Probe sowie eine separate, ausdrücklich als Legacy gekennzeichnete Verbindung,
  die 2025-06-18 aushandelte und Tools auflistete. Keine Tool-Aufrufe oder Zugangsdaten.
- Einen Opt-in-Beobachter und fünf Offline-Tests hinzugefügt, die stillen Downgrade zurückweisen,
  Autorisierungsfehler getrennt behandeln und verhindern, dass ein Legacy-Katalog als
  Juli-Nachweis beschrieben wird. Die Beispiel-CI führt sie erneut aus, wenn sich ein Mitschnitt ändert.
- Die Fähigkeitsmatrix und den Implementierungsbericht aktualisiert und dabei die
  Hinweise zu gehosteten Foundry-Endpunkten sowie die Beobachtung vom 3. Dezember beibehalten.

## 4. Dezember 2026

### Produktionslücken im Entscheidungspapier schließen

- Praktische Labs hinzugefügt, jeweils mit lokalen Fixtures und Negativtests:
  - [Dauerhafte Tasks](./05-AdvancedTopics/mcp-tasks/README.md): Opt-in,
    gespeicherte Handles, `tasks/update` Eingabe, Abbruchabsicht und ein
    abweichender Aufrufer wird abgewiesen.
  - [Gateway-Richtlinie](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    Routing und `Mcp-Param-*` Header werden mit dem Body abgeglichen, Step-up der Berechtigungen,
    und W3C-Trace-Kontext.
  - [Wahlmodul zur Enterprise-Authentifizierung](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    Benutzerdelegierung, Client-Anmeldedaten und der EMA-ID-JAG-Austausch mit
    drei verschiedenen Zielgruppen.
  - [Discover ist kein Vertrauensnachweis](./06-CommunityContributions/discover-vs-trust/README.md):
    lokale `server.json` Validierung, Beta-Erweiterungen nach Entwicklungsstufe gekennzeichnet und ein
    Skill-Wahlmodul, das einen vertrauenswürdigen Skill mit einer veränderten Version vergleicht.
  - [Einen November-Peer migrieren](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    alte und neue Traces, ein Fehler bei stillem Downgrade und eine Migrationskarte
    pro Sprache. Python-, TypeScript-, C#-, Rust- und Java-Lösungen verwenden dieselben eingefrorenen Peers mit ihrem jeweils eigenen SDK und weisen nach, dass ein Berechtigungsfehler
    niemals die ältere Revision auswählt.
    niemals die ältere Revision auswählt.
  - [Zwei echte Replikate](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    und [Tool-Design](./08-BestPractices/tool-design/README.md).
- Vorhandene Lektionen erweitert:
  - 3.18 erhält einen Zustimmungsablauf im URL-Modus.
  - 3.19 erhält Deduplizierung auf Anwendungsebene und einen Wire-Recorder.
  - 5.4 stellt jetzt explizite Argumente, Ressourcen-URIs und Autorisierung in den Mittelpunkt.
  - 5.6 trägt jetzt den Titel „Ein Modell direkt aufrufen“.
  - Die Lifecycle-Sätze in 3.2 und 3.13 behaupten nicht mehr, dass es eine allgemeingültige erste
    Anfrage gibt.
- Die Lektion zum zustandslosen Kern nach Java und Rust portiert und die Lektion zu mehreren Roundtrips nach Java. Alle fünf Sprachen spielen jetzt in der Beispiel-CI ein gemeinsames Wire-Transkript ab.
  Die Lektion zum zustandslosen Kern nach Java und Rust portiert und die Lektion zu mehreren Roundtrips nach Java. Alle fünf Sprachen spielen jetzt in der Beispiel-CI ein gemeinsames Wire-Transkript ab.
  Die Lektion zum zustandslosen Kern nach Java und Rust portiert und die Lektion zu mehreren Roundtrips nach Java. Alle fünf Sprachen spielen jetzt in der Beispiel-CI ein gemeinsames Wire-Transkript ab.
- Festgestellt, dass `serveStdio` des TypeScript-SDKs 2.4.0 nach der ersten modernen Anfrage keine Prüfung der Protokollversion mehr durchführt
  TypeScript-Beispiel zum zustandslosen Kern ergänzt eine gekennzeichnete Prüfung für jede Anfrage, die
  zurückgibt `-32022`, und die
  [TypeScript-Migrationskarte](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  erläutert warum.
- Die# C-Beispiele und -Tests von `ModelContextProtocol` 2.4.0 auf 2.4.1 aktualisiert.
- Einen auf
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`festgelegten Upstream-Konformitätsworkflow hinzugefügt. Er führt den Server aus Lektion 3.17
  gegen eine aufgezeichnete Baseline bekannter Fehler aus, verlangt, dass ein Fixture-Server alle erforderlichen Szenarien besteht, und dass ein absichtlich fehlerhafter
  Server die Versionsprüfungen nicht besteht.
  Server die Versionsprüfungen nicht besteht.
- Aktualisiert `AGENTS.md`: den Umfang 00–12, die datierte SDK-Matrix und die
  Unterscheidung zwischen Inspector, Paketwiederherstellung und Konformitätsergebnissen.
- TypeScript-Portierungen der
  [Caching-Übung](./04-PracticalImplementation/caching/typescript/README.md),
  der [Übung zur Gateway-Richtlinie](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  und des Kernvertrags des
  [Wahlmoduls zur Enterprise-Authentifizierung](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  hinzugefügt. Jede wird in der Beispiel-CI ausgeführt.
- Aufgezeichnete Traces zu [Echtzeit-Streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  und [Zuverlässigkeits-Sidecars](./08-BestPractices/reliability-sidecars/README.md):
  „später erneut fragen“, „mir mitteilen, wenn sich der Katalog ändert“ und „mir mitteilen, wie diese
  Anfrage läuft“ nebeneinander hinzugefügt, jeweils mit einem Fehler-Trace.
- Eine [Fähigkeitsmatrix](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  hinzugefügt, die für jede Sprachzelle den Nachweis oder einen Grund für UNVERIFIED angibt.

### Labs zu Abonnements und Caching hinzufügen

- Hinzugefügt: [Lektion 3.19](./03-GettingStarted/19-subscriptions/README.md) in
  Python: ein `subscriptions/listen` Stream mit Ressourcenfilter, der
  bestätigte Filter und die Abonnement-ID, Cache-Verdrängung bei `ResourceUpdated`,
  ordnungsgemäßem Serverende und erneutes Abhören mit erneutem Abruf, da verpasste
  Ereignisse nicht erneut abgespielt werden. Acht SDK-Tests laufen in CI, darunter abrupte Transport-EOFs, eine neue Verbindung, die Abgleichung veralteter Caches und Aktualisierungen nach der Wiederherstellung.
  Ereignisse nicht erneut abgespielt werden. Acht SDK-Tests laufen in CI, darunter abrupte Transport-EOFs, eine neue Verbindung, die Abgleichung veralteter Caches und Aktualisierungen nach der Wiederherstellung.
- Das [Caching-Lab](./04-PracticalImplementation/caching/README.md) zu
  Modul 4 hinzugefügt: `ttlMs` und `cacheScope` Hinweise, `use`/`refresh`/`bypass` Cache-
  Modi, Verdrängung veralteter Cursor und partitionierte gemeinsam genutzte Speicher. Private Cache-Partitionen enthalten die validierten Anmeldedaten und den effektiven Autorisierungskontext, nicht nur eine Benutzer-ID. Regressionstests decken eingeschränkte Berechtigungsbereiche, Tokenrotation, Richtlinienänderungen und Mandantenwechsel für dieselbe Identität ab.
  Modi, Verdrängung veralteter Cursor und partitionierte gemeinsam genutzte Speicher. Private Cache-Partitionen enthalten die validierten Anmeldedaten und den effektiven Autorisierungskontext, nicht nur eine Benutzer-ID. Regressionstests decken eingeschränkte Berechtigungsbereiche, Tokenrotation, Richtlinienänderungen und Mandantenwechsel für dieselbe Identität ab.
  Modi, Verdrängung veralteter Cursor und partitionierte gemeinsam genutzte Speicher. Private Cache-Partitionen enthalten die validierten Anmeldedaten und den effektiven Autorisierungskontext, nicht nur eine Benutzer-ID. Regressionstests decken eingeschränkte Berechtigungsbereiche, Tokenrotation, Richtlinienänderungen und Mandantenwechsel für dieselbe Identität ab.
  Modi, Verdrängung veralteter Cursor und partitionierte gemeinsam genutzte Speicher. Private Cache-Partitionen enthalten die validierten Anmeldedaten und den effektiven Autorisierungskontext, nicht nur eine Benutzer-ID. Regressionstests decken eingeschränkte Berechtigungsbereiche, Tokenrotation, Richtlinienänderungen und Mandantenwechsel für dieselbe Identität ab.
- Das Inspector-Nachrichtenprotokoll korrigiert: (ein Beispiel mit Discovery zuerst, kein
  obligatorischer Handshake); die Hinweise zu `ping` Client-Lektion und Discovery, die
  Anforderungen der Sicherheitslektion `_meta` und OAuth-Härtungspunkte sowie die Formulierungen zur Wiederherstellung von Abonnements und zu Erweiterungsstufen im
  Leitfaden vom 2026-07-28 aktualisiert.
  Unter den Best Practices ist jetzt der `task` Ergebnistyp der Tasks-Erweiterung aufgeführt.

### Geklüftete Anfragen über das neue Gateway weiterleiten

- Behoben, dass das TypeScript-Gateway in Lektion 3.17 für gültige geklüftete Anfragen HTTP 500 zurückgab: Dazu wird der eingehende Transfer-Encoding-Header entfernt, bevor der gepufferte Body weitergeleitet wird. Tests mit mehreren Replikaten senden geklüftete Anfragen jetzt direkt durch das Gateway jeder Sprache, ohne den Test-Recorder.
  Behoben, dass das TypeScript-Gateway in Lektion 3.17 für gültige geklüftete Anfragen HTTP 500 zurückgab: Dazu wird der eingehende Transfer-Encoding-Header entfernt, bevor der gepufferte Body weitergeleitet wird. Tests mit mehreren Replikaten senden geklüftete Anfragen jetzt direkt durch das Gateway jeder Sprache, ohne den Test-Recorder.
  Behoben, dass das TypeScript-Gateway in Lektion 3.17 für gültige geklüftete Anfragen HTTP 500 zurückgab: Dazu wird der eingehende Transfer-Encoding-Header entfernt, bevor der gepufferte Body weitergeleitet wird. Tests mit mehreren Replikaten senden geklüftete Anfragen jetzt direkt durch das Gateway jeder Sprache, ohne den Test-Recorder.
  Behoben, dass das TypeScript-Gateway in Lektion 3.17 für gültige geklüftete Anfragen HTTP 500 zurückgab: Dazu wird der eingehende Transfer-Encoding-Header entfernt, bevor der gepufferte Body weitergeleitet wird. Tests mit mehreren Replikaten senden geklüftete Anfragen jetzt direkt durch das Gateway jeder Sprache, ohne den Test-Recorder.

### Prozessstart-Abhängigkeit neuer Beispiele patchen

- Die transitive Abhängigkeit beider neuer TypeScript-Beispiele `cross-spawn` auf
  den verifizierten Upstream-Commit der Version 7.1.0 festgelegt, passend zu den vorhandenen Beispielen.
  Damit werden [Befehlsinjektionen über Windows-Batchdateien](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  und [Argumentinjektionen unter Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  behoben, ohne die MCP-SDK-Versionen zu ändern.

### Beispiele für mehrstufige Elicitation hinzufügen

- Hinzugefügt: [Lektion 3.18](./03-GettingStarted/18-multi-round-trip/README.md) in
  Python, TypeScript und C#: Auswahl eines nicht sensiblen Stils mit expliziten Benutzerentscheidungen, geschütztem Zustand, neuen Wiederholungs-IDs und exakter Zustandsrückgabe.
  Auswahl eines nicht sensiblen Stils mit expliziten Benutzerentscheidungen, geschütztem Zustand, neuen Wiederholungs-IDs und exakter Zustandsrückgabe.
- Prüfungen der Fähigkeiten, Annahme,/Ablehnung,/Abbruch, fehlerhafter Eingaben, Manipulation, Ablauf,
  Aufrufer-/Argumentbindung und Wiederholung anhand tatsächlicher SDK-Server und -Clients hinzugefügt. Die Vorschau ist schreibgeschützt; der Zustandsschutz setzt keine Einmalverwendung durch.
  Argumentbindung und Wiederholung anhand tatsächlicher SDK-Server und -Clients hinzugefügt. Die Vorschau ist schreibgeschützt; der Zustandsschutz setzt keine Einmalverwendung durch.
- Die neuen Lektionen zu Elicitation und explizitem Kontext sind mit der
  [Anmerkung zum Sampling-Ersatz](./03-GettingStarted/14-sampling/README.md).
  verknüpft. Beispiele mit direktem Provider bleiben der empfohlene Ersatz für die Generierung.

### Moderne zustandslose Beispiele hinzufügen

- Hinzugefügt: [Lektion 3.17](./03-GettingStarted/17-stateless-core/README.md) in Python,
  TypeScript und C#: echte Discovery, unabhängige Anfrage-Metadaten, explizite an den Aufrufer gebundene Basket-Handles, Dokumente aus einer Zulassungsliste und zwei SDK-Listener hinter einem Round-Robin-Gateway.
  TypeScript und C
  hinter einem Round-Robin-Gateway.
- Wire- und SDK-Client-Tests für Fortsetzung über Replikate hinweg, Eigentümerschaft, Header-Konsistenz, Versionsfehler und private Cache-Hinweise hinzugefügt. Das Beispiel verwendet Lehridentitäten für Loopback-Verbindungen und prozessinternen gemeinsamen Speicher, keine Produktionsauthentifizierung oder verteilte Persistenz.
  Wire- und SDK-Client-Tests für Fortsetzung über Replikate hinweg, Eigentümerschaft, Header-Konsistenz, Versionsfehler und private Cache-Hinweise hinzugefügt. Das Beispiel verwendet Lehridentitäten für Loopback-Verbindungen und prozessinternen gemeinsamen Speicher, keine Produktionsauthentifizierung oder verteilte Persistenz.
  Wire- und SDK-Client-Tests für Fortsetzung über Replikate hinweg, Eigentümerschaft, Header-Konsistenz, Versionsfehler und private Cache-Hinweise hinzugefügt. Das Beispiel verwendet Lehridentitäten für Loopback-Verbindungen und prozessinternen gemeinsamen Speicher, keine Produktionsauthentifizierung oder verteilte Persistenz.
  Wire- und SDK-Client-Tests für Fortsetzung über Replikate hinweg, Eigentümerschaft, Header-Konsistenz, Versionsfehler und private Cache-Hinweise hinzugefügt. Das Beispiel verwendet Lehridentitäten für Loopback-Verbindungen und prozessinternen gemeinsamen Speicher, keine Produktionsauthentifizierung oder verteilte Persistenz.

### Verwundbare dotenv-Abhängigkeiten patchen

- Die Python-Lösungen für Modellclients und bereichsbezogene Authentifizierung von
  `python-dotenv==1.2.1` auf `1.2.2`aktualisiert, die erste gepatchte Version für
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Die Sicherheitsempfehlung betrifft das Folgen symbolischer Links beim `.env` Umschreiben; diese
  Beispiele laden Umgebungsdateien, statt die betroffenen Schreib-APIs aufzurufen.
- Die beiden anderen dotenv-Warnmeldungen bezogen sich auf Manifeste aus Lektion 3.14, die in der Entfernungsschicht gelöscht wurden. GitHub meldet die Warnungen 1602
  und/1603 nach der Entfernung als behoben
  sobald die Änderungen den Standard-Branch erreicht hatten; sie wurden nicht manuell geschlossen.

### Ungültige eigenständige MCP-Beispiele entfernen

- Den verwaisten Rust-Client-Eintrag entfernt: Sein veralteter Lifecycle und der nicht vorhandene
  Geschwisterpfad werden durch den ausführbaren
  [modernen Rust-Client](./03-GettingStarted/02-client/solution/rust/README.md).
- ersetzt. Den eigenständigen Sampling-Code aus Lektion 3.14, die Produktzuweisung und den doppelten Vergleich mit direktem Provider entfernt. Sampling bleibt selbst innerhalb von MRTR veraltet;
  Sampling bleibt selbst innerhalb von MRTR veraltet;
  das [hierauf folgende](./03-GettingStarted/14-sampling/README.md)
  verweist auf Clients mit direktem Provider, direkte Generierung und aktuelle Elicitation.
- Navigation und Zugehörigkeit zur Beispielsuite aktualisiert. Integrität der Fortsetzung,
  Ablauf, Anforderungs/Aufruferbindung und Replay-Prüfungen bleiben in einer
  ausschließlich für Elicitation vorgesehenen Test-Fixture; ein veralteter Sampling-Payload ist nicht erforderlich.
- Die [Lektion „Was hat sich geändert?“](./01-CoreConcepts/mcp-2026-07-28.md),
  die Lektionen zu explizitem Kontext und direkter Generierung aus Modul 05 sowie historische
  Einträge unten bleiben erhalten. SDK-Versionen wurden nicht geändert und es wurde kein neues Curriculum-Beispiel hinzugefügt.
- Übersetzungsdateien wurden nicht bearbeitet. Genaue Entfernungen, Ersatzlinks,
  Validierungsgrenzen und Quellen für die Neugenerierung sind im
  [Migrationsprotokoll](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP-Migrationsprüfung der Beispiele für 2026-07-28

Eine Prüfung aller Beispiele anhand der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
ergab, dass das Repository bereits die Ziel-SDKs verwendet; daher fällt die Migration klein aus. Das
vollständige Inventar und die Ergebnisse stehen in
[der Arbeitsdatei/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Datenbank-Labs-Server (`11-MCPServerHandsOnLabs/solution`)** ruft den veralteten Protokollierungshelfer des SDK nicht mehr auf.
  Das Berichtstool protokolliert eine bereinigte
  Zeilenanzahl über Pythons `logging` Modul auf stderr, da die Logging-
  Funktion in 2026-07-28 veraltet ist. Die Wire-Tests und der englische Labortext
  wurden entsprechend angepasst; die Testsuite besteht nun, wenn Deprecation-
  Warnungen als Fehler behandelt werden.
- **TypeScript-stdio-Server (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  Die Paketbeschreibung nennt jetzt die Spezifikation 2026-07-28 statt 2025-11-25.
  Der Code verwendete bereits den modernen `serveStdio` Einstiegspunkt.
- SDK-Versionen wurden nicht geändert; die vorhandenen Fixierungen entsprechen bereits den aktuellen Zielversionen.

## 3. Dezember 2026

Die Einträge für dieses Datum sind vom neuesten zum ältesten sortiert.

### Abdeckung von Microsoft Foundry Toolbox (Phasen 1–3)

Am 3. Dezember 2026 als drei aufeinander aufbauende PRs zusammengeführt:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (Phase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (Phase 2) und
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (Phase 3),
jeweils aufbauend auf der vorherigen.

- **Unterschiede zwischen Foundry Toolkit, Toolbox und der MCP-Brücke erläutert** in Lektion 3.7 und
  Lektion 5.13. Querverlinkte Glossareinträge für Foundry Toolkit, Foundry
  Toolbox und MCP-Brücke hinzugefügt; damit umfasst das
  [Glossar](./00-Introduction/glossary.md) 45 Begriffe (#1335).
- **Optionale Lektion 3.16 hinzugefügt:
  [Was ist Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  gekennzeichnet als *Optional – Cloud erforderlich*. Sie listet die Tools einer Toolbox mit MCP
  Inspector und einem Python-Client auf und erklärt, dass `require_approval=always`
  ein Aufruf am Endpunkt nicht blockiert wird; außerdem enthält sie Schritte zur Bereinigung. Offline-
  Tests befinden sich in `03-GettingStarted/tests/python/test_toolbox.py`; Live-Ausführungen
  mit einer echten Toolbox wurden nicht durchgeführt (#1336).
- **Optionale Lektion 5.18 hinzugefügt:
  [Gehosteter Agent mit Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  gekennzeichnet als *Optional – Cloud erforderlich*, mit Beispielen ausschließlich für Python und .NET. Ein
  Aufrufer fragt den Benutzer vor jedem genehmigungspflichtigen Tool um Erlaubnis und verweigert den Aufruf, wenn niemand
  antworten kann. Die Lektion behandelt außerdem die Fixierung von Versionen, die Toolsuche und
  die Anmeldung im Namen des Benutzers, kennzeichnet Vorschaufunktionen und enthält
  Schritte zur Bereinigung. Offline-Genehmigungstests laufen in CI (mit pytest für Python und einem
  .NET-Smoke-Test-Runner); Live-Ausführungen mit einer echten Toolbox wurden nicht durchgeführt
  (#1337).
- **Beide Lektionen wurden als *Optional – Cloud erforderlich*** in der README im Stammverzeichnis,
  im Studienleitfaden und in den Lektionenlisten der Module 03 und 05 aufgeführt. Jeder Eintrag
  weist darauf hin, dass die Lektion kostenpflichtige (Azure-Ressourcen)benötigt. Die Registrierungsdatei für die Beispielvalidierung
  (`.github/samples.json`) enthält jetzt das Python-Beispiel aus Lektion 3.16 und die
  .NET-Projekte aus Lektion 5.18; Dependabot prüft NuGet-Pakete unter
  `05-AdvancedTopics`.
- **Validierung des Hauptbranches:** Beim `main` Commit `8c13e61`hat der
  [Lauf der Beispielvalidierung](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  alle 31 Jobs bestanden ((einen Auswahljob und 30 Beispielprojekt-Jobs)). Dazu
  gehören die Python-Tests für Modul 03, die Lektion 3.16 abdecken, sowie die Jobs für Python und .NET aus Lektion 5.18. Der
  CodeQL-Lauf
  [hat alle sechs Sprachanalysen bestanden. Die Beispielvalidierungsläufe für die beiden früheren](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  Merge-Commits wurden abgebrochen, weil der Workflow laufende Ausführungen
  bei einem neueren Push abbricht. Die Beispieltests laufen offline; keines
  davon verwendete eine Live-Toolbox, Azure-Ressourcen oder ein bereitgestelltes
  Modell.
- Die Kompatibilität der Toolbox mit MCP `2026-07-28` wurde in diesem Kurs nicht getestet. Das
  Tracking-Issue
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)wurde
  mit dem Hinweis geschlossen, dass die Validierung mit dem Toolbox-Team weiterverfolgt wird.
  Hier ist kein Ergebnis eines Kompatibilitätstests dokumentiert.
- Änderungen an englischen Quelltexten müssen automatisch neu übersetzt werden, einschließlich der neuen
  Lektion und der Beispiel-READMEs. Generierte Übersetzungen und übersetzte Abbildungen
  wurden nicht bearbeitet.

### Lernpfad für Einsteiger und aktueller Status

In PRs zusammengeführt [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
bis [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)– jeweils ein
PR pro Bereich. Dabei handelte es sich überwiegend um Dokumentationsänderungen, aber vier PRs änderten auch Code, Notebooks oder Tests,
wie unten aufgeführt (.).

- **Die README im Stammverzeichnis neu auf einen schnellen Einstieg** ausgerichtet, mit Lernzielen, einem fünfstufigen
  Lernpfad, Angaben zu Niveau und Zeitaufwand sowie wichtigen Vorkenntnissen.
  Informationen zum Maintainer-Status wurden aus den Lernmaterialien entfernt und in dieses
  Änderungsprotokoll und den [Bericht zu den Korrekturmaßnahmen](./REMEDIATION_REPORT.md).
- **Glossar** mit 42 grundlegenden Begriffen in
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) hinzugefügt und
  der [Studienleitfaden](./study_guide.md) um Lernpfade ergänzt, darunter eine
  Schnellspur (00, 01, 03.01, 03.02, 03.13, dann 02) mit Zeitangaben.
- **Alle 13 Module (00-12)** für Einsteiger überarbeitet, mit klareren Zielen,
  Voraussetzungen und nächsten Schritten. Der PR zu jedem Modul listet die geänderten englischen
  Quellen auf.
- **Code und Tests passend zu den Lektionen geändert:**
  - Von einem Modell vorgeschlagene Tool-Aufrufe erfordern jetzt in den LLM-Client-Lösungen
    für alle fünf Sprachen eine Genehmigung; außerdem kennzeichnet die MCP-Apps-Lektion ihre Steuerelemente.
    (#1332).
  - Die TypeScript-Lösung für einfache Authentifizierung verarbeitet Token-Dateien in einem eigenen
    Modul und enthält Token-Tests (#1332).
  - Einen Python-Rechner-Test
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) und einen
    Dokumenttest für das Datenbank-Lab
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Zwei Notebooks aus Modul 05 überarbeitet (#1323) und die Registrierungsdatei für die Beispielvalidierung
    sowie (`.github/samples.json`) deren Tests aktualisiert (#1332).
- **Validierung des Hauptbranches:** Beim `main` Commit `5fea3b7`hat der
  [Lauf der Beispielvalidierung](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  alle 29 Jobs bestanden ((einen Auswahljob und 28 Beispielprojekt-Jobs)); außerdem hat der
  [CodeQL-Lauf](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  alle sechs Sprachanalysen bestanden. Diese Zahlen beziehen sich ausschließlich auf diese Workflows.
  Sie belegen nicht, dass jedes Lektionen-Snippet ausgeführt werden kann, und decken keine Live-
  Anbieter, grafischen Tools oder unterstützenden Technologien, den Datenschutz bei Token-Dateien unter Windows
  oder den Abschluss von Sicherheitswarnungen ab.
- Änderungen an englischen Quelltexten müssen automatisch neu übersetzt werden. Seit dem 2. Dezember wurden keine Übersetzungsänderungen
  übernommen, daher können übersetzte Fassungen diesen Aktualisierungen hinterherhinken.
  Generierte Übersetzungen und übersetzte Abbildungen wurden nicht bearbeitet.

### MCP-Migration 2026-07-28, CI-Abdeckung und Abhängigkeitsaktualisierungen

Am 3. Dezember 2026 in PRs zusammengeführt
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) bis
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Erstparteienlektionen und Beispiele in den Modulen 00–12 migriert** auf MCP
  `2026-07-28`: zustandslose Anfragen, `server/discover`, Anforderungsmetadaten,
  `resultType`sowie die überarbeiteten Autorisierungs- und Sicherheitshinweise. Modul-
  PRs: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)und
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Veraltete oder nicht unterstützte Beispiele** (mit erfundenen APIs, veralteten
  Nebenkanälen sowie nicht belegten Statistiken und Konformitätsaussagen) durch
  ausführbare, aktuelle Beispiele ersetzt.
- **Die modulbezogenen Abhängigkeitsaktualisierungen** für die Module 02, 03, 04 und
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)zusammengeführt;
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Die
  vollständige Migration von Modul 04 in #1301 ersetzt die minimale Aktualisierung #1282.
- **Abdeckung für Beispielvalidierung und Aktualisierungen hinzugefügt** in
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): eine
  Beispielregistrierung, pfadbasierte native Validierung, Manifest-Erkennung und
  Dependabot-Abdeckung. Hinzu kam auch der [Bericht zu den Korrekturmaßnahmen.](./REMEDIATION_REPORT.md).
  Fehlende Befehle, Exit-Codes ungleich null und eine leere Testerkennung führen zum Fehlschlag, statt
  übersprungen zu werden.
- **Aktualisierungen historischer Dokumente** zusammengeführt
  [in PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Reguläre Abhängigkeitsaktualisierungen zusammengeführt:** `@modelcontextprotocol/node` 2.1.0 in
  dem CIMD-/DCR-Authentifizierungsbeispiel (#1304), Spring-Boot-Starter-Parent 4.2.0 (#1313),
  sowie pydantic, httpx und python-dotenv (#1314 bis #1317).
- Zusammengeführte Patches belegen nicht, dass GitHub-Sicherheitswarnungen geschlossen sind.
  Maintainer sollten den Status der Warnungen, das Scannen nach Geheimnissen und die effektiven
  CodeQL-Einstellungen mit autorisiertem Zugriff auf den Tab „Security“ bestätigen. Einzelheiten bleiben aus dieser
  öffentlichen Datei heraus.

### Historische Ausgangslage und Navigation zu Korrekturmaßnahmen

- Den [Prüfbericht](./AUDIT_REPORT.md) als historische Ausgangslage vom 2. Dezember gekennzeichnet,
  ohne die ursprünglichen Zahlen oder Ergebnisse der Beispiele nachträglich zu ändern.
- Auf den [Bericht zu den Korrekturmaßnahmen](./REMEDIATION_REPORT.md) für nachfolgende
  Änderungen, die aktuelle Verifizierungsabdeckung und verbleibende Hindernisse verwiesen. Dieses
  Begleitdokument wurde in
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Verantwortlichkeiten von Host, Client, Server und Modell in der README im Stammverzeichnis
  und im Studienleitfaden klargestellt. SDK-Versionen allein belegen keine Konformität.
- Den frühen, paginierten Dependabot-Warnungsschnappschuss vom 3. Dezember (185
  mit zurückgegebenen Datensätzen, von denen einer bereits behoben war,) als historischen und nicht als aktuellen
  Warnungsstatus festgehalten. Offene Patches bedeuten nicht, dass Warnungen geschlossen sind; nicht zugängliche Einstellungen für das Scannen nach Geheimnissen
  und Sicherheitseinstellungen bleiben unverifiziert.

## 2. Dezember 2026

### Validierungsprüfung und Protokollklarstellungen

- Einen datierten [Prüfbericht](./AUDIT_REPORT.md) mit einer auf offiziellen Quellen beruhenden
  Ausgangslage, einem Beispielinventar, beobachteten Befehlsresultaten, Abdeckungslücken und
  priorisierten Folgearbeiten hinzugefügt. Dies ist eine Teilprüfung, keine Sicherheitsfreigabe
  und keine Behauptung, dass jedes Beispiel funktioniert.
- Das `2026-07-28` MRTR-Beispiel, erforderliche Ergebnis- und Cache-Felder,
  Entfernungen bei Transporten, Erkennungsanforderungen und Prüfungen des Ausstellers von Autorisierungsantworten korrigiert.
  Integritätsschutz und Aufruferbindung für zurückgespiegelte Zustände klargestellt.
- Absichtlich beibehaltene Legacy-SDK-Beispiele von der Verfügbarkeit aktueller SDKs unterschieden
  und die Bezeichnungen „Tasks“ und „SSE“ im Studienleitfaden korrigiert.
- Vorbereitete separate Korrekturen für modulbezogene Abhängigkeiten und den Rechner; ihr
  Prüfungs- und Zusammenführungsstatus sind im Auditbericht festgehalten und für die
  spätere Migration im [Behebungsbericht](./REMEDIATION_REPORT.md).
- Ebenfalls am 2. Dezember zusammengeführt: Der Python-Client verarbeitet jetzt die Paginierung des
  Toolkatalogs ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  fehlerhafte Links zu Advanced-Security-Ressourcen wurden korrigiert
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python-
  Beispiele wurden an unterstützte MCP-SDK-Versionen angepasst
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), und
  routinemäßige Abhängigkeitsaktualisierungen wurden übernommen (#1257 bis #1269 sowie #1273 bis
  #1276).
- Englische Quelltextänderungen müssen automatisch neu übersetzt werden. Generierte Übersetzungen
  und übersetzte Bilder wurden nicht bearbeitet.

## 9. September 2026

### MCP-Abgleich mit der endgültigen Spezifikation 2026-07-28

Der englische Lehrplan wurde von Release-Candidate- und `2025-11-25`
Baseline-Empfehlungen auf die endgültige MCP- `2026-07-28` Spezifikation aktualisiert.

- **Aktualisiert**: Versionsangaben, Spezifikationslinks, Hinweise zu zustandslosen
  Anfragen, `server/discover`Streamable-HTTP-Headern und dem Lebenszyklus der Tasks-
  Erweiterung in 38 englischsprachigen Dokumentationsdateien.
- **Korrigiert**: Elicitation verwendet jetzt `elicitation/create`Sampling verwendet
  `sampling/createMessage`, und `InputRequiredResult.resultType` verwendet
  `"input_required"`.
- **Ersetzt**: Die unzutreffende Lektion zum Unterhaltungszustand von Root Context durch eine
  protokollkonforme Roots-Lektion zu informativen Dateisystemhinweisen, dem
  aktuellen Ablauf mit mehreren Roundtrips, Sicherheitsgrenzen und Migrationsoptionen.
- **Präzisiert**: Roots, Sampling, Logging und Dynamic Client Registration sind
  veraltet in `2026-07-28`, mit den empfohlenen Ersatzlösungen und dem frühesten
  dokumentierten Entfernungstermin.
- **Gekennzeichnet**: Beispiele, die weiterhin von MCP `2025-11-25`, HTTP+SSE,
  Initialisierungs-Handshakes oder Protokollsitzungen abhängen, bleiben als Beispiele zur
  Legacy-Kompatibilität erhalten und werden nicht als aktuelle Implementierungen dargestellt.
- **Sicherheitsleitfäden**: Die eigenständigen Sicherheitsleitfäden wurden aktualisiert und verwenden jetzt
  Autorisierung pro Anfrage sowie explizite Anwendungszustands-Handles statt
  entfernter Protokollsitzungs-IDs. Client-ID-Metadatendokumente sind jetzt der
  bevorzugte Registrierungsweg; DCR wird nur noch aus Kompatibilitätsgründen dokumentiert.
- **Ergänzendes Material**: Der Studienleitfaden, die Checkliste für Mitwirkende, die
  Fallstudie zu Publora und die APIM-Fallstudie wurden aktualisiert. Der APIM-Rundgang empfiehlt nun
  den aktuellen Streamable-HTTP- `/mcp` Endpunkt anstelle des veralteten `/sse`.
- **Kanonische Links**: Veraltete und Entwurfs-URLs zu Spezifikationen wurden in englischen
  Quell-Markdown-Dateien durch versionierte Links `2026-07-28` ersetzt, wobei explizite Links
  auf Legacy-Versionen beibehalten wurden, wenn ein Beispiel weiterhin an ältere Tools gebunden ist.
- **Stabile Dateinamen**: Der Leitfaden zur endgültigen Spezifikation und zwei Sicherheitsleitfäden wurden
  umbenannt, sodass Release-Candidate- und Jahreszusätze entfallen; anschließend wurden alle englischen
  Hyperlinks auf ihre stabilen Pfade aktualisiert.
- **Neues Autorisierungsbeispiel**: Ein getesteter
  [MCP-Ressourcenserver in TypeScript `2026-07-28` wurde hinzugefügt,](./02-Security/samples/cimd-dcr-auth/README.md)
  der bevorzugte Client-ID-Metadatendokumente mit dem veralteten Fallback für die Dynamic
  Client Registration vergleicht. Das Beispiel umfasst RFC-9728-Erkennung, JWKS-
  Validierung, Berechtigungsbereiche pro Tool, zwölf Tests und eine Auth0-Einrichtungsanleitung.
- **Übersetzungsumfang**: Es wurden nur englischsprachige Quelldateien bearbeitet; generierte
  Übersetzungen und übersetzte Bilder bleiben unverändert, da sie automatisch übersetzt werden.

## 29. Juli 2026

### Neuer Begleitinhalt zu Modul 08: Reliability-Sidecars und sichere Wiederholungsversuche

Eine herstellerneutrale Begleitlektion für MCP-Tools, die reale Auswirkungen
haben, wurde hinzugefügt. Sie entspricht der endgültigen `2026-07-28` Spezifikation.

- **Neu**: Die [Begleitlektion zu Reliability-Sidecars][reliability-sidecar]
  verwendet eine Geschichte über ein Support-Ticket, zwei Mermaid-Diagramme und einen Entscheidungsablauf für Wiederholungsversuche,
  um stabile Operationsschlüssel, atomare Annahme von Duplikaten,
  Abgleich, Nachweise und die Grenze der Tasks-Erweiterung zu erläutern.
- **Neu**: Eine Übung zur Fehlerinjektion mit Python-Standardbibliothek und SQLite
  verwendet getrennte Operations- und Ticket-Datenspeicher, um eine Antwort zu veranschaulichen, die verloren geht,
  nachdem eine externe Wirkung übernommen wurde. Sechs deterministische Tests decken naive
  Duplikation, abgesicherte Wiederherstellung nach einem Neustart, Payload-Konflikte, zwischengespeicherte Ergebnisse,
  aktive Ansprüche und die gleichzeitige Annahme doppelter Anfragen ab.
- **Aktualisiert**: Modul 08 verweist jetzt auf die Begleitlektion und benennt das
  endgültige `2026-07-28` zustandslose Anfragemodell, unterscheidet OpenTelemetry-
  Beobachtbarkeit vom veralteten MCP-Logging-Feature und beschränkt sein
  allgemeines Beispiel für Wiederholungsversuche auf schreibgeschützte Vorgänge.
- **Optional**: Die Lektion überträgt ihre portablen Konzepte auf eine gekennzeichnete Community-
  Implementierung, ohne den gehosteten Dienst oder einen Netzwerkaufruf zum Bestandteil
  der Übung zu machen.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. Juli 2026

### Neue Lektion: Der MCP-Spezifikations-Release-Candidate 2026-07-28

Eine Erläuterung des bevorstehenden `2026-07-28` Release-Candidates der MCP-Spezifikation (wurde hinzugefügt, angekündigt am 21. Mai 2026; die endgültige Veröffentlichung ist für den 28. Juli 2026 geplant), zusammengefasst aus dem [offiziellen Ankündigungs-Blogbeitrag](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Die Baseline des Lehrplans bleibt **MCP-Spezifikation 2025-11-25** bis zur Veröffentlichung der neuen Version unverändert; daher wird dies als vorausschauende Orientierung und nicht als Überarbeitung bestehender Lektionen präsentiert.

- **Neu**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — eine vollständige Lektion zum zustandslosen Protokollkern (Entfernung des `initialize` Handshakes und `Mcp-Session-Id`), der neuen `Mcp-Method`/`Mcp-Name` Routing-Header, `ttlMs`/`cacheScope` Caching-Metadaten, des W3C Trace Context in `_meta`, des formalen Extensions-Frameworks (MCP Apps und der neuen Tasks-Erweiterung), sechs SEPs zur Härtung der Autorisierung und der Veraltung von Roots/Sampling/Logging sowie der Umstellung auf das vollständige JSON Schema 2020-12 für Tool-Schemas.
- **Aktualisiert** mit zukunftsweisenden Hinweisen, die auf die neue Lektion verweisen:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): Versionshinweis zum Protokoll, Abschnitte zu Sampling/Roots/Logging/Tasks sowie „Was kommt als Nächstes?“
  - [02-Security/README.md](./02-Security/README.md): Hinweis zur Härtung der Autorisierung
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): Hinweis zum zustandslosen Transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): Hinweis zur Veraltung von Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): Hinweise zur Veraltung von Logging und zur Tasks-Erweiterung
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): Hinweis zu zustandslosem/Sitzungsrouting
  - [README.md](./README.md): Hinweis „Ausblick“ im Abschnitt zur Spezifikation und ein neuer `1.1` Eintrag in der Tabelle der Lehrplanmodule
  - [study_guide.md](./study_guide.md): zukunftsweisender Aufzählungspunkt unter der Übersicht der Core Concepts sowie ein datierter Nachtrag
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): Hinweis zur `mcp-session-id` Transportübersicht vor dem zustandslosen Anfragemodell
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): Hinweis in der Modulübersicht zu Root Contexts/Veraltungen von Sampling sowie die Tasks-Erweiterung
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): Hinweis zur Härtung der Autorisierung

## 24. Juni 2026

### Neue Lektion: MCP in der Copilot-App verwenden

- [Abschnitt zu Tools](./12-tooling/README.md) Abschnitt zu Tools hinzugefügt.
- [MCP in der Copilot-App](./12-tooling/01-copilot-app/README.md)

## 16. Juni 2026

### Abgleich mit der MCP-Spezifikation und Validierung der Beispiele

Der Lehrplan wurde anhand der aktuellen **MCP-Spezifikation 2025-11-25** und der neuesten offiziellen SDKs validiert. Anschließend wurden die verbliebenen veralteten Spezifikationsverweise korrigiert und bestätigt, dass sich die zentralen Beispiele weiterhin erstellen und ausführen lassen.

#### Korrekturen der Spezifikationsversion (2025-06-18 / 2025-03-26 → 2025-11-25)

Englische Inhalte wurden aktualisiert, wenn sie eine ältere Spezifikationsrevision noch als den *aktuellen/neuesten* Standard bezeichneten; Links wurden auf die kanonischen `modelcontextprotocol.io` Spezifikationspfade umgestellt:
- **05-AdvancedTopics/mcp-security/README.md**: Das Banner „Aktueller Standard“, die Einleitung, die Überschrift zu den zentralen Sicherheitsprinzipien, die Überschrift zu den verbindlichen Anforderungen, der Abschnitt zu Microsoft Entra ID, die Links unter „Referenzen und Ressourcen“ sowie der abschließende Sicherheitshinweis wurden aktualisiert (8 Verweise) auf 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Der Spezifikationslink unter „Zusätzliche Ressourcen“ und das Banner „Aktueller Standard“ wurden auf 2025-11-25 aktualisiert
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Der veraltete Link zu `2025-03-26` security-and-trust wurde durch die aktuelle Seite mit den Best Practices zur Sicherheit für 2025-11-25 ersetzt
- **03-GettingStarted/14-sampling/README.md**: Der Link zur offiziellen Sampling-Dokumentation wurde auf 2025-11-25 aktualisiert
- **03-GettingStarted/05-stdio-server/README.md**: Der Verweis auf die „aktuelle MCP-Spezifikation“ in der Gegenwartsform und der Spezifikationslink unter „Zusätzliche Ressourcen“ wurden auf 2025-11-25 aktualisiert (Historische Hinweise zur SSE-Veraltung wurden zur Wahrung der Genauigkeit beibehalten)

#### Validierung der Beispiele mit aktuellen SDKs

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` wurde aufgelöst `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` wurde ohne Typfehler erfolgreich abgeschlossen — vorhandene `McpServer`/`StdioServerTransport` APIs bleiben gültig
- **Python (03-GettingStarted/01-first-server/solution/python)**: In einer isolierten Umgebung validiert `.venv` mit `mcp[cli]` (1.27.2); `py_compile` wurde erfolgreich abgeschlossen und `FastMCP.list_tools()` gab korrekt zurück: `add` und `subtract` Tools
- Bestätigt, dass sich alle Beispiel- `@modelcontextprotocol/sdk` Versionsbereiche (`>=1.26.0` / `^1.26.0` / `^1.27.0`) problemlos zur aktuellen Version `1.29.0` auflösen lassen, ohne Änderungen an der API, die zu Inkompatibilitäten führen

#### Abgleich der Abhängigkeitsversionen (Schließen von Versionslücken)

Veraltete SDK-Versionen wurden angehoben, damit jedes Beispiel dem aktuellen MCP-Release folgt und der repo-weiten Konvention entspricht:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Angehoben `@modelcontextprotocol/sdk` von `^1.8.0` → `>=1.26.0` und die veraltete Beschreibung des `"updated for MCP 2025-06-18"` Pakets aktualisiert auf `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** und **lab4/code/github_mcp_server/pyproject.toml**: Die festgelegte Version wurde angehoben auf `mcp==1.23.0` → `mcp>=1.26.0`; beide Dateien wurden neu generiert `uv.lock` Dateien (`uv lock`) sodass die Lockdateien zur aktuellen Version `mcp 1.27.2` aufgelöst werden und mit den Manifesten synchron bleiben

#### Lückenanalyse des Lehrplans — Abdeckung der neuesten Spezifikationsfunktionen

Es wurde überprüft, dass der Lehrplan bereits alle in MCP 2025-11-25 eingeführten/und erweiterten Grundbausteine abdeckt; es bestehen daher keine Inhaltslücken:
- **Sampling**: Lektion 03-GettingStarted/14-sampling sowie 05-AdvancedTopics/mcp-sampling
- **Elicitation (einschließlich URL-Modus)**: Dokumentiert in 01-CoreConcepts und 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumentiert in 00-Introduction, 01-CoreConcepts und 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimentelle, lang laufende Vorgänge)**: Dokumentiert in 01-CoreConcepts und 05-AdvancedTopics/mcp-protocol-features
- **Tool-Anmerkungen** (`readOnlyHint` / `destructiveHint`): Dokumentiert in 01-CoreConcepts und 05-AdvancedTopics/mcp-protocol-features

### Sicherheitshärtung und Behebung von Abhängigkeitslücken

Eine vollständige Sicherheitsprüfung aller Abhängigkeitsmanifeste und des Beispielquellcodes wurde durchgeführt. Dabei wurden sämtliche gemeldeten npm-Sicherheitshinweise und ein Befund auf Codeebene behoben. Nach der Behebung weisen die `npm audit` Berichte **0 Schwachstellen** in jedem geprüften Verzeichnis aus.

#### npm-Abhängigkeitsschwachstellen (transitive) — Behoben

Alle 15 eingecheckten Dateien wurden geprüft. Die Schwachstellen beschränkten sich auf transitive Abhängigkeiten des MCP-Inspector-Entwicklertools, des OpenAI-Clients und des MCP-SDKs; sie sind nun alle behoben, ohne die Beispiele zu beeinträchtigen: `package-lock.json` Dateien. Die Schwachstellen beschränkten sich auf transitive Abhängigkeiten des MCP-Inspector-Entwicklertools, des OpenAI-Clients und des MCP-SDKs; sie sind nun alle behoben, ohne die Beispiele zu beeinträchtigen:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** und **lab3/code/weather_mcp/inspector**: Aktualisiert `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), wodurch die gebündelten `ajv`, `brace-expansion`, `diff`, `path-to-regexp` und `ws` einen npm `overrides` hinzugefügt, der die gepatchte Version erzwingt `shell-quote@1.8.4` um die verbleibende kritische Sicherheitslücke zu beseitigen, die von `concurrently`; beide Lockfiles neu generiert (jetzt 0 Schwachstellen)
- **03-GettingStarted/samples/typescript**: `npm audit fix` Abhängigkeit aktualisiert `qs` (mittlere) auf eine gepatchte Version
- **03-GettingStarted/samples/javascript**: `npm audit fix` Abhängigkeit aktualisiert `hono` (mittlere) auf eine gepatchte Version
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` Abhängigkeit aktualisiert `form-data` (hohe) auf eine gepatchte Version
- **03-GettingStarted/11-simple-auth/solution/typescript**: Die fehlende `package-lock.json` generiert, sodass das Projekt reproduzierbar und überprüfbar ist (0 Schwachstellen)

#### Sicherheitskorrektur auf Codeebene (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Entfernt `shell=True` aus dem `open_in_vscode` Tool. Die vorherige Implementierung `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` ermöglichte es, Shell-Metazeichen in einem Ordnerpfad als Teil eines `cmd.exe` (Befehlsinjektionsvektors)zu interpretieren. Jetzt wird der aufgelöste `Code.exe` direkt mit dem Ordner als Argument gestartet – ohne Shell –, was funktional gleichwertig und sicher ist

#### Python-Abhängigkeitsprüfung

- Alle Python-Anforderungssätze geprüft mit `pip-audit`. `05-AdvancedTopics` und `03-GettingStarted/samples/python` gemeldet: **keine bekannten Schwachstellen** (deren `mcp` / `httpx` / `pydantic` / `python-dotenv` Bereiche aktuelle gepatchte Versionen ergeben)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` meldete die transitive Abhängigkeit **`werkzeug` 3.1.1** mit drei Hinweisen auf DoS-Angriffe durch Windows-Gerätenamen – `safe_join` mit drei `CVE-2025-66221`, `CVE-2026-21860`, und `CVE-2026-27199` (alle in 3.1.6 behoben). Eine explizite Sicherheitsfixierung hinzugefügt `werkzeug>=3.1.6` damit die gepatchte Version verwendet wird; überprüft, dass die Einschränkung mit dem `chainlit` / `mcp` / `semantic-kernel` Stack

### Umbenennung des Produkts

Alle Lehrplaninhalte wurden aktualisiert, um die Umbenennung von Microsoft-Produkten widerzuspiegeln:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discord-Community-Link aktualisiert
- **AGENTS.md**: Discord-Serververweis aktualisiert
- **README.md**: Verweise auf das Technologie-Ökosystem aktualisiert
- **study_guide.md**: Fallstudienverweise aktualisiert
- **05-AdvancedTopics/README.md**: Titel und Beschreibung von Modul 5.13 aktualisiert
- **05-AdvancedTopics/mcp-integration/README.md**: Abschnittsüberschrift und Beschreibung aktualisiert
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Modultitel und -inhalt vollständig aktualisiert
- **05-AdvancedTopics/mcp-security-entra/README.md**: Querverweis aktualisiert
- **07-LessonsfromEarlyAdoption/README.md**: Fallstudienverweise aktualisiert
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Überschrift von Abschnitt 9, Badges und Funktionen aktualisiert
- **08-BestPractices/README.md**: Discord-Community-Link aktualisiert
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Verweis auf den Discord-Kanal aktualisiert
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Verweis auf die Modellbereitstellung aktualisiert
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Tabelle der KI-Dienste aktualisiert
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Ressourcenverweise aktualisiert

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: Verweise im Hauptlehrplan aktualisiert
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Modultitel, Überblick und alle Modulüberschriften aktualisiert
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Titel, Lernziele, Einrichtungsanweisungen und Ressourcen aktualisiert
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Titel, Lernziele, Tabelle der MCP-Hosts und Querverweise aktualisiert
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Titel, Badges, Voraussetzungen und Ressourcen aktualisiert
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Verweise auf Agent Builder und Feedback-Link aktualisiert
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Voraussetzungen und Verweise auf Erweiterungen aktualisiert

---

## 11. April 2026

### Neue Lektion, Dokumentationskorrekturen und Abhängigkeitsaktualisierungen

#### Neue Lehrplaninhalte hinzugefügt

**Modul 05 – Fortgeschrittene Themen**
- **Lektion 5.17: Adversariales Multi-Agenten-Reasoning mit MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Neuer umfassender Leitfaden zum adversarialen Debattenmuster für Multi-Agenten-Systeme
  - Mermaid-Architekturdiagramm: zwei Agenten → gemeinsamer MCP-Server → Debattenprotokoll → Beurteiler → Urteil
  - Gemeinsamer MCP-Toolserver (`web_search` + `run_python`) in Python und TypeScript implementiert
  - Gegensätzliche Systemaufforderungen (DAFÜR / DAGEGEN / Beurteiler) mit expliziten Anforderungen an die Toolverwendung
  - Debattenorchestrator in Python, TypeScript und C# zur Verwaltung der Runden und Weiterleitung der Argumente
  - MCP `ClientSession` Anbindung des Orchestrators an echte Tool-Aufrufe
  - Anwendungsfalltabelle (Erkennung von Halluzinationen, Bedrohungsmodellierung, Überprüfung des API-Designs, Faktenprüfung, Technologieauswahl)
  - Sicherheitsaspekte: isolierte Ausführung, Validierung von Tool-Aufrufen, Ratenbegrenzung, Audit-Protokollierung
  - Strukturierte Übung mit drei praktischen Szenarien (Codeüberprüfung, Architekturentscheidung, Inhaltsmoderation)

#### Dokumentationskorrekturen

**Modul 03 – Erste Schritte**
- **05-stdio-server/README.md**: Unvollständiges TypeScript-stdio-Serverbeispiel korrigiert – fehlende Instanziierung des Transports ergänzt (`new StdioServerTransport()`) sowie `server.connect(transport)` Aufruf ergänzt, um es an die Python- und .NET-Beispiele im selben Abschnitt anzugleichen
- **14-sampling/README.md**: Tippfehler korrigiert – `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Lehrplanaktualisierungen

**Hauptdatei README.md**
- Eintrag 5.17 hinzugefügt (Adversariales Multi-Agenten-Reasoning mit MCP) mit direktem Link zur neuen Lektion in die Lehrplantabelle aufgenommen

**05-AdvancedTopics/README.md**
- Zeile für Lektion 5.17 zur Lektionentabelle hinzugefügt

**study_guide.md**
- Thema „Adversariales Multi-Agenten-Reasoning“ zur Mindmap und zur Beschreibung der fortgeschrittenen Themen hinzugefügt

#### Code- und Sicherheitskorrekturen

**Modul 05 – Adversariale Agenten (`mcp-adversarial-agents`)**
- **Sicherheitskorrektur – Befehlsinjektion**: Ersetzt `execSync` Shell-Interpolation durch `execFile` + `promisify` im TypeScript- `run_python` Tool und damit die Angriffsfläche für Befehlsinjektionen beseitigt (LLM-gesteuerter Code wird nun als wörtliches argv-Element ohne Beteiligung einer Shell übergeben)
- **Anbindung der MCP-Tool-Schleife**: Den Python-Debattenorchestrator aktualisiert, sodass er den `AsyncAnthropic` Client verwendet (anstelle blockierender synchroner Aufrufe `Anthropic`), eine aktive `ClientSession` direkt an jeden Agenten-Durchlauf übergibt, Tooldefinitionen über `session.list_tools()` bei jedem Durchlauf abruft und `tool_use` Blöcke über `session.call_tool()` in einer Schleife ausführt, bis das Modell eine endgültige Textantwort ausgibt

#### Abhängigkeitsaktualisierungen

- Aktualisiert `hono` in mehreren Paketen auf 4.12.12 (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Aktualisiert `@hono/node-server` in TypeScript-Paketen von 1.19.11 auf 1.19.13
- Aktualisiert `cryptography` in Python-Paketen von 46.0.5 auf 46.0.7 (Labs 3 und 4 von 10-StreamliningAIWorkflows)
- Aktualisiert `lodash` im Inspector von 10-StreamliningAIWorkflows von 4.17.23 auf 4.18.1

#### Übersetzungen

- Übersetzungen für über 48 Sprachen mit den neuesten Quelltextänderungen synchronisiert (i18n-Aktualisierung)

---

## 5. Februar 2026

### Repositoryweite Validierung und Verbesserungen der Navigation

#### Neue Lehrplaninhalte hinzugefügt

**Modul 03 – Erste Schritte**
- **12-mcp-hosts/README.md**: Neuer umfassender Leitfaden zur Einrichtung von MCP-Hosts
  - Konfigurationsbeispiele für Claude Desktop, VS Code, Cursor, Cline und Windsurf
  - JSON-Konfigurationsvorlagen für alle wichtigen Hosts
  - Vergleichstabelle der Transporttypen (stdio, SSE/HTTP, WebSocket)
  - Behebung häufiger Verbindungsprobleme
  - Bewährte Sicherheitspraktiken für die Hostkonfiguration

- **13-mcp-inspector/README.md**: Neuer Leitfaden zur Fehlersuche mit MCP Inspector
  - Installationsmethoden (npx, npm global, aus dem Quellcode)
  - Verbindung zu Servern über stdio und HTTP/SSE
  - Workflows für Tools, Ressourcen und Prompts testen
  - VS-Code-Integration mit MCP Inspector
  - Häufige Szenarien bei der Fehlersuche samt Lösungen

**Modul 04 – Praktische Implementierung**
- **pagination/README.md**: Neuer Leitfaden zur Implementierung der Paginierung
  - Muster für cursorbasierte Paginierung in Python, TypeScript und Java
  - Clientseitige Verarbeitung der Paginierung
  - Strategien für das Cursor-Design (undurchsichtig oder strukturiert)
  - Empfehlungen zur Leistungsoptimierung

**Modul 05 – Fortgeschrittene Themen**
- **mcp-protocol-features/README.md**: Neuer ausführlicher Überblick über Protokollfunktionen
  - Implementierung von Fortschrittsbenachrichtigungen
  - Muster für den Abbruch von Anforderungen
  - Ressourcenvorlagen mit URI-Mustern
  - Verwaltung des Serverlebenszyklus
  - Steuerung der Protokollierungsstufe
  - Muster zur Fehlerbehandlung mit JSON-RPC-Codes

#### Navigationskorrekturen (Über 24 Dateien aktualisiert)

**READMEs der Hauptmodule**
 Verweisen jetzt sowohl auf die erste Lektion ALS AUCH auf das nächste Modul

**Unterdateien zu 02-Security**
- Alle 5 ergänzenden Sicherheitsdokumente enthalten jetzt eine „Wie geht es weiter?“-Navigation:

**Dateien zu 09-CaseStudy**
- Alle Fallstudien-Dateien verfügen jetzt über eine fortlaufende Navigation:

**Labs von 10-StreamliningAI**
Abschnitt „Wie geht es weiter?“ zur Übersicht von Modul 10 und zu Modul 11 hinzugefügt

#### Code- und Inhaltskorrekturen

**SDK- und Abhängigkeitsaktualisierungen**
Leere openai-Version korrigiert auf `^4.95.0`
SDK aktualisiert von `^1.8.0` auf `>=1.26.0`
mcp-Versionsfixierungen aktualisiert auf `>=1.26.0`

**Codekorrekturen**
Ungültiges Modell korrigiert `gpt-4o-mini` auf `gpt-4.1-mini`

**Inhaltskorrekturen**
Defekten Link korrigiert `READMEmd` → `README.md`, Lehrplanüberschrift korrigiert `Module 1-3` → `Module 0-3`, Pfad mit falscher Groß-/Kleinschreibung korrigiert
Beschädigten doppelten Inhalt zu Fallstudie 5 entfernt

**Verbesserungen für Einsteiger**
Geeignete Einführung, Lernziele und Voraussetzungen für Einsteiger hinzugefügt

#### Lehrplanaktualisierungen

**Hauptdatei README.md**
- Einträge 3.12 (MCP-Hosts), 3.13 (MCP Inspector), 4.1 (Paginierung), 5.16 (Protokollfunktionen) zur Lehrplantabelle hinzugefügt

**Modul-READMEs**
Lektionen 12 und 13 zur Lektionenliste hinzugefügt
Abschnitt „Praktische Leitfäden“ mit Link zur Paginierung hinzugefügt
Lektionen 5.15 (Benutzerdefinierter Transport) und 5.16 (Protokollfunktionen)

**study_guide.md**
- Mindmap mit allen neuen Themen aktualisiert: Einrichtung von MCP-Hosts, MCP Inspector, Paginierungsstrategien, ausführlicher Überblick über Protokollfunktionen

## 28. Jan. 2026

### Überprüfung der Konformität mit der MCP-Spezifikation 2025-11-25

#### Erweiterung der Kernkonzepte (01-CoreConcepts/)
- **Neues Client-Primitiv – Roots**: Umfassende Dokumentation zum Roots-Client-Primitiv hinzugefügt, mit dem Server Dateisystemgrenzen und Zugriffsberechtigungen erkennen können
- **Tool-Annotationen**: Dokumentation zu Annotationen für das Toolverhalten hinzugefügt (`readOnlyHint`, `destructiveHint`) für fundiertere Entscheidungen bei der Toolausführung
- **Tool-Aufrufe beim Sampling**: Sampling-Dokumentation aktualisiert und um `tools` und `toolChoice` Parameter für modellgesteuerte Tool-Aufrufe während Sampling-Anforderungen ergänzt
- **URL-Modus für die Eingabeaufforderung**: Dokumentation zur URL-basierten Eingabeaufforderung für externe Webinteraktionen hinzugefügt, die vom Server initiiert werden
- **Aufgaben (Experimentell)**: Neuen Abschnitt zur Dokumentation der experimentellen Tasks-Funktion für Wrapper zur dauerhaften Ausführung und zum verzögerten Abruf von Ergebnissen hinzugefügt
- **Unterstützung für Symbole**: Vermerkt, dass Tools, Ressourcen, Ressourcenvorlagen und Prompts nun Symbole als zusätzliche Metadaten enthalten können

#### Dokumentationsaktualisierungen
- **README.md**: Verweis auf die MCP-Spezifikationsversion 2025-11-25 und Erläuterung der datumsbasierten Versionierung hinzugefügt
- **study_guide.md**: Curriculum-Übersicht um Tasks und Tool-Anmerkungen im Abschnitt „Kernkonzepte“ ergänzt; Zeitstempel des Dokuments aktualisiert

#### Überprüfung der Spezifikationskonformität
- **Protokollversion**: Überprüft, dass alle Dokumentationsverweise auf die aktuelle MCP-Spezifikation 2025-11-25 verweisen
- **Architekturausrichtung**: Zweischichtige Architektur bestätigt (Datenebene + Transportebene) Genauigkeit der Dokumentation
- **Dokumentation der Grundelemente**: Server-Grundelemente validiert (Ressourcen, Prompts, Tools) sowie Client-Grundelemente (Sampling, Elicitation, Logging, Roots)
- **Transportmechanismen**: Genauigkeit der Dokumentation zu STDIO- und Streamable-HTTP-Transport überprüft
- **Sicherheitsleitlinien**: Übereinstimmung mit der aktuellen Dokumentation zu MCP Security Best Practices bestätigt

#### Dokumentierte wichtige MCP-Funktionen von 2025-11-25
- **OpenID-Connect-Ermittlung**: Ermittlung des Authentifizierungsservers über OIDC
- **OAuth-Client-ID-Metadatendokumente**: Empfohlener Mechanismus zur Clientregistrierung
- **JSON Schema 2020-12**: Standarddialekt für MCP-Schemadefinitionen
- **SDK-Stufensystem**: Anforderungen an die Unterstützung und Wartung von SDK-Funktionen formalisiert
- **Governance-Struktur**: Arbeitsgruppen und Interessengruppen in der MCP-Governance formalisiert

### Umfassende Aktualisierung der Sicherheitsdokumentation (02-Sicherheit/)

#### Workshop des MCP Security Summit (Sherpa) Integration
- **Neue praxisorientierte Schulungsressource**: Umfassende Integration mit dem [Workshop des MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) in der gesamten Sicherheitsdokumentation hinzugefügt
- **Abdeckung der Expeditionsroute**: Den vollständigen Übergang von Lager zu Lager vom Basislager bis zum Gipfel dokumentiert
- **OWASP-Ausrichtung**: Alle Sicherheitsleitlinien sind nun den Risiken im OWASP MCP Azure Security Guide zugeordnet

#### Integration der OWASP MCP Top 10
- **Neuer Abschnitt**: Tabelle zu den zehn größten OWASP-MCP-Sicherheitsrisiken mit Azure-Gegenmaßnahmen zur Hauptdatei Security README hinzugefügt
- **Risikobasierte Dokumentation**: mcp-security-controls-2025.md mit OWASP-MCP-Risikoverweisen für jede Sicherheitsdomäne aktualisiert
- **Referenzarchitektur**: Auf die Referenzarchitektur und Implementierungsmuster des OWASP MCP Azure Security Guide verwiesen

#### Aktualisierte Sicherheitsdateien
- **README.md**: Übersicht des Sherpa-Workshops, Tabelle der Expeditionsroute, Zusammenfassung der zehn größten OWASP-MCP-Risiken und Abschnitt zu praxisorientierten Schulungen hinzugefügt
- **mcp-security-controls-2025.md**: Kopfzeile auf Februar 2026 aktualisiert, OWASP-Risikoverweise hinzugefügt (MCP01-MCP08), Inkonsistenz bei der Spezifikationsversion behoben
- **mcp-security-best-practices-2025.md**: Abschnitt zu Sherpa- und OWASP-Ressourcen hinzugefügt, Zeitstempel aktualisiert
- **mcp-best-practices.md**: Abschnitt zu praxisorientierten Schulungen mit Sherpa- und OWASP-Links hinzugefügt
- **azure-content-safety-implementation.md**: OWASP-MCP06-Verweis, Ausrichtung an Sherpa Camp 3 und Abschnitt zu weiteren Ressourcen hinzugefügt

#### Neue Ressourcenlinks hinzugefügt
- [Workshop des MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Einzelseiten zu OWASP-MCP-Risiken (MCP01-MCP10)

### Ausrichtung des gesamten Curriculums an der MCP-Spezifikation 2025-11-25

#### Modul 03 – Erste Schritte
- **SDK-Dokumentation**: Go SDK zur offiziellen SDK-Liste hinzugefügt; alle SDK-Verweise an die MCP-Spezifikation 2025-11-25 angepasst
- **Klarstellung zum Transport**: Beschreibungen des STDIO- und HTTP-Streaming-Transports mit ausdrücklichen Spezifikationsverweisen aktualisiert

#### Modul 04 – Praktische Implementierung
- **SDK-Aktualisierungen**: Go SDK hinzugefügt; SDK-Liste mit Verweis auf die Spezifikationsversion aktualisiert
- **Autorisierungsspezifikation**: Link zur MCP-Autorisierungsspezifikation auf die aktuelle Version 2025-11-25 aktualisiert

#### Modul 05 – Fortgeschrittene Themen
- **Neue Funktionen**: Hinweis zu neuen Funktionen der MCP-Spezifikation 2025-11-25 hinzugefügt (Tasks, Tool-Anmerkungen, Elicitation im URL-Modus, Roots)
- **Sicherheitsressourcen**: OWASP MCP Top 10 und Links zum Sherpa-Workshop zu den zusätzlichen Referenzen hinzugefügt

#### Modul 06 – Beiträge aus der Community
- **SDK-Liste**: Swift- und Rust-SDKs hinzugefügt; Spezifikationslink auf 2025-11-25 aktualisiert
- **Spezifikationsverweis**: MCP-Spezifikationslink auf die direkte Spezifikations-URL aktualisiert

#### Modul 07 – Erkenntnisse aus der frühen Einführung
- **Ressourcenaktualisierungen**: Link zur MCP-Spezifikation 2025-11-25 und OWASP MCP Top 10 zu den zusätzlichen Ressourcen hinzugefügt

#### Modul 08 – Best Practices
- **Spezifikationsversion**: Verweis auf die MCP-Spezifikation auf 2025-11-25 aktualisiert
- **Sicherheitsressourcen**: OWASP MCP Top 10 und Sherpa-Workshop zu den zusätzlichen Referenzen hinzugefügt

#### Modul 10 – Optimierung von KI-Workflows
- **Aktualisierung des Badges**: MCP-Versionsbadge von der SDK-Version geändert (1.9.3) in die Spezifikationsversion (2025-11-25)
- **Ressourcenlinks**: MCP-Spezifikationslink aktualisiert; OWASP MCP Top 10 hinzugefügt

#### Modul 11 – Praktische MCP-Server-Labs
- **Spezifikationsverweis**: MCP-Spezifikationslink auf die Version 2025-11-25 aktualisiert
- **Sicherheitsressourcen**: OWASP MCP Top 10 zu den offiziellen Ressourcen hinzugefügt

## 18. Dezember 2025

### Aktualisierung der Sicherheitsdokumentation – MCP-Spezifikation 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) – Aktualisierung der Spezifikationsversion
- **Aktualisierung der Protokollversion**: Auf den Verweis auf die neueste MCP-Spezifikation 2025-11-25 aktualisiert (veröffentlicht am 25. November 2025)
  - Alle Verweise auf die Spezifikationsversion von 2025-06-18 auf 2025-11-25 aktualisiert
  - Datumsangaben in Dokumenten vom 18. August 2025 auf den 18. Dezember 2025 aktualisiert
  - Überprüft, dass alle Spezifikations-URLs auf die aktuelle Dokumentation verweisen
- **Inhaltsvalidierung**: Umfassende Validierung der Best Practices für Sicherheit anhand der neuesten Standards
  - **Microsoft-Sicherheitslösungen**: Aktuelle Terminologie und Links für Prompt Shields überprüft (zuvor „Erkennung von Jailbreak-Risiken“), Azure Content Safety, Microsoft Entra ID und Azure Key Vault
  - **OAuth 2.1-Sicherheit**: Übereinstimmung mit den neuesten Best Practices für OAuth-Sicherheit bestätigt
  - **OWASP-Standards**: Aktualität der Verweise auf die OWASP Top 10 für LLMs validiert
  - **Azure-Dienste**: Alle Links und Best Practices zur Microsoft-Azure-Dokumentation überprüft
- **Ausrichtung an Standards**: Bestätigt, dass alle referenzierten Sicherheitsstandards aktuell sind
  - NIST-KI-Risikomanagement-Framework
  - ISO 27001:2022
  - Best Practices für OAuth 2.1-Sicherheit
  - Azure-Sicherheits- und Compliance-Frameworks
- **Implementierungsressourcen**: Alle Links und Ressourcen der Implementierungsleitfäden validiert
  - Authentifizierungsmuster für Azure API Management
  - Integrationsleitfäden für Microsoft Entra ID
  - Verwaltung von Geheimnissen mit Azure Key Vault
  - DevSecOps-Pipelines und Überwachungslösungen

### Qualitätssicherung der Dokumentation
- **Spezifikationskonformität**: Sichergestellt, dass alle verbindlichen MCP-Sicherheitsanforderungen (MÜSSEN/DÜRFEN NICHT) mit der neuesten Spezifikation übereinstimmen
- **Aktualität der Ressourcen**: Alle externen Links zu Microsoft-Dokumentation, Sicherheitsstandards und Implementierungsleitfäden überprüft
- **Abdeckung der Best Practices**: Umfassende Abdeckung von Authentifizierung, Autorisierung, KI-spezifischen Bedrohungen, Lieferkettensicherheit und Unternehmensmustern bestätigt

## 6. Oktober 2025

### Erweiterung des Abschnitts „Erste Schritte“ – Fortgeschrittene Servernutzung und einfache Authentifizierung

#### Fortgeschrittene Servernutzung (03-GettingStarted/10-advanced)
- **Neues Kapitel hinzugefügt**: Einen umfassenden Leitfaden zur fortgeschrittenen Nutzung von MCP-Servern eingeführt, der sowohl reguläre als auch Low-Level-Serverarchitekturen behandelt.
  - **Regulärer Server im Vergleich zu Low-Level-Server**: Detaillierter Vergleich und Codebeispiele in Python und TypeScript für beide Ansätze.
  - **Handlerbasiertes Design**: Erläuterung der handlerbasierten Verwaltung von Tools,/Ressourcen/und Prompts für skalierbare, flexible Serverimplementierungen.
  - **Praktische Muster**: Praxisnahe Szenarien, in denen Low-Level-Servermuster für fortgeschrittene Funktionen und Architekturen von Vorteil sind.

#### Einfache Authentifizierung (03-GettingStarted/11-simple-auth)
- **Neues Kapitel hinzugefügt**: Schritt-für-Schritt-Anleitung zur Implementierung einfacher Authentifizierung in MCP-Servern.
  - **Konzepte der Authentifizierung**: Klare Erläuterung des Unterschieds zwischen Authentifizierung und Autorisierung sowie der Verwaltung von Anmeldeinformationen.
  - **Implementierung der Basisauthentifizierung**: Middlewarebasierte Authentifizierungsmuster in Python (Starlette) und TypeScript (Express), mit Codebeispielen.
  - **Übergang zu fortgeschrittener Sicherheit**: Anleitung zum Einstieg mit einfacher Authentifizierung und zum anschließenden Wechsel zu OAuth 2.1 und RBAC, mit Verweisen auf fortgeschrittene Sicherheitsmodule.

Diese Ergänzungen bieten praktische, handlungsorientierte Anleitungen zum Erstellen robusterer, sicherer und flexiblerer MCP-Serverimplementierungen und schlagen eine Brücke zwischen grundlegenden Konzepten und fortgeschrittenen Mustern für den Produktionseinsatz.

## 29. September 2025

### Labs zur Datenbankintegration in MCP-Servern – Umfassender praxisorientierter Lernpfad

#### 11-MCPServerHandsOnLabs – Neuer vollständiger Lehrplan zur Datenbankintegration
- **Vollständiger Lernpfad mit 13 Labs**: Umfassenden praxisorientierten Lehrplan zum Erstellen produktionsreifer MCP-Server mit PostgreSQL-Datenbankintegration hinzugefügt
  - **Praxisnahe Implementierung**: Anwendungsfall für Zava-Retail-Analysen zur Veranschaulichung unternehmensgerechter Muster
  - **Strukturierter Lernfortschritt**:
    - **Labs 00–03: Grundlagen** – Einführung, Kernarchitektur, Sicherheit und Mandantenfähigkeit, Einrichtung der Umgebung
    - **Labs 04–06: Erstellen des MCP-Servers** – Datenbankdesign und Schema, Implementierung des MCP-Servers, Entwicklung von Tools  
    - **Labs 07–09: Erweiterte Funktionen** – Integration semantischer Suche, Tests und Debugging, VS-Code-Integration
    - **Labs 10–12: Produktion und Best Practices** – Bereitstellungsstrategien, Überwachung und Beobachtbarkeit, Best Practices und Optimierung
  - **Unternehmenstechnologien**: FastMCP-Framework, PostgreSQL mit pgvector, Azure-OpenAI-Embeddings, Azure Container Apps, Application Insights
  - **Erweiterte Funktionen**: Sicherheit auf Zeilenebene (RLS), semantische Suche, mandantenübergreifender Datenzugriff, Vektoreinbettungen, Echtzeitüberwachung

#### Terminologie vereinheitlicht – Umstellung von Modulen auf Labs
- **Umfassende Dokumentationsaktualisierung**: Alle README-Dateien in 11-MCPServerHandsOnLabs systematisch aktualisiert, sodass durchgehend die Bezeichnung „Lab“ statt „Modul“ verwendet wird
  - **Abschnittsüberschriften**: „Inhalt dieses Moduls“ in allen 13 Labs in „Inhalt dieses Labs“ geändert
  - **Inhaltsbeschreibungen**: „Dieses Modul bietet …“ in der gesamten Dokumentation in „Dieses Lab bietet …“ geändert
  - **Lernziele**: „Am Ende dieses Moduls …“ in „Am Ende dieses Labs …“ geändert 
  - **Navigationslinks**: Alle Verweise auf „Modul XX:“ in Querverweisen und Navigation in „Lab XX:“ geändert
  - **Fortschrittsverfolgung**: „Nach Abschluss dieses Moduls …“ in „Nach Abschluss dieses Labs …“ geändert
  - **Technische Verweise beibehalten**: Python-Modulverweise in Konfigurationsdateien beibehalten (z. B. `"module": "mcp_server.main"`)

#### Erweiterung des Studienleitfadens (study_guide.md)
- **Visuelle Curriculum-Übersicht**: Neuen Abschnitt „11. Labs zur Datenbankintegration“ mit umfassender Visualisierung der Lab-Struktur hinzugefügt
- **Repository-Struktur**: Von zehn auf elf Hauptabschnitte aktualisiert und um eine detaillierte Beschreibung von 11-MCPServerHandsOnLabs ergänzt
- **Hinweise zum Lernpfad**: Navigationsanweisungen erweitert, sodass sie die Abschnitte 00–11 abdecken
- **Abdeckung der Technologien**: Details zur Integration von FastMCP, PostgreSQL und Azure-Diensten hinzugefügt
- **Lernergebnisse**: Entwicklung produktionsreifer Server, Muster zur Datenbankintegration und Unternehmenssicherheit hervorgehoben

#### Erweiterung der Struktur der Haupt-README
- **Lab-basierte Terminologie**: Hauptdatei README.md in 11-MCPServerHandsOnLabs aktualisiert, damit durchgehend die Lab-Struktur verwendet wird
- **Organisation des Lernpfads**: Klarer Fortschritt von grundlegenden Konzepten über fortgeschrittene Implementierung bis hin zur Bereitstellung in der Produktionsumgebung
- **Praxisbezug**: Praktisches, handlungsorientiertes Lernen mit unternehmensgerechten Mustern und Technologien im Mittelpunkt

### Verbesserungen an Qualität und Einheitlichkeit der Dokumentation
- **Schwerpunkt auf praxisorientiertem Lernen**: Praktischen, auf Labs basierenden Ansatz in der gesamten Dokumentation verstärkt
- **Schwerpunkt auf Unternehmensmustern**: Produktionsreife Implementierungen und Sicherheitsaspekte für Unternehmen hervorgehoben
- **Technologieintegration**: Umfassende Abdeckung moderner Azure-Dienste und Integrationsmuster für KI
- **Lernfortschritt**: Klarer, strukturierter Weg von grundlegenden Konzepten bis zur Bereitstellung in der Produktionsumgebung

## 26. September 2025

### Erweiterung der Fallstudien – Integration der GitHub-MCP-Registry

#### Fallstudien (09-CaseStudy/) – Schwerpunkt auf der Entwicklung des Ökosystems
- **README.md**: Umfassend erweitert und um eine ausführliche Fallstudie zur GitHub-MCP-Registry ergänzt
  - **Fallstudie zur GitHub-MCP-Registry**: Neue ausführliche Fallstudie zur Einführung der MCP-Registry von GitHub im September 2025
    - **Problemanalyse**: Detaillierte Untersuchung der Herausforderungen bei der fragmentierten Suche nach und Bereitstellung von MCP-Servern
    - **Lösungsarchitektur**: Zentraler Registry-Ansatz von GitHub mit Installation in VS Code per Mausklick
    - **Geschäftliche Auswirkungen**: Messbare Verbesserungen beim Onboarding und der Produktivität von Entwicklern
    - **Strategischer Mehrwert**: Schwerpunkt auf modularer Agentenbereitstellung und Interoperabilität zwischen Tools
    - **Entwicklung des Ökosystems**: Positionierung als grundlegende Plattform für agentische Integration
  - **Erweiterte Struktur der Fallstudien**: Alle sieben Fallstudien mit einheitlicher Formatierung und umfassenden Beschreibungen aktualisiert
    - Azure AI Travel Agents: Schwerpunkt auf der Multi-Agenten-Orchestrierung
    - Azure DevOps-Integration: Schwerpunkt auf Workflow-Automatisierung
    - Echtzeitabruf von Dokumentation: Implementierung eines Python-Konsolenclients
    - Interaktiver Generator für Studienpläne: dialogbasierte Web-App mit Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Umfassendes Fazit**: Überarbeiteter Fazitabschnitt mit sieben Fallstudien zu verschiedenen Dimensionen der MCP-Implementierung
    - Unternehmensintegration, Multi-Agenten-Orchestrierung, Entwicklerproduktivität
    - Kategorisierung in Ökosystementwicklung und Bildungsanwendungen
    - Erweiterte Einblicke in Architekturmustern, Implementierungsstrategien und Best Practices
    - Hervorhebung von MCP als ausgereiftem, produktionsbereitem Protokoll

#### Aktualisierungen des Studienleitfadens (study_guide.md)
- **Visuelle Lehrplanübersicht**: Mindmap aktualisiert, um GitHub MCP Registry im Abschnitt „Fallstudien“ aufzunehmen
- **Beschreibung der Fallstudien**: Von allgemeinen Beschreibungen zu einer detaillierten Aufschlüsselung von sieben umfassenden Fallstudien erweitert
- **Repository-Struktur**: Abschnitt 10 aktualisiert, um die umfassende Abdeckung der Fallstudien mit spezifischen Implementierungsdetails widerzuspiegeln
- **Integration des Änderungsprotokolls**: Eintrag vom 26. September 2025 hinzugefügt, der die Aufnahme von GitHub MCP Registry und die Erweiterungen der Fallstudien dokumentiert
- **Datumsaktualisierungen**: Zeitstempel in der Fußzeile aktualisiert, um die jüngste Überarbeitung widerzuspiegeln (26. September 2025)

### Verbesserungen der Dokumentationsqualität
- **Konsistenzverbesserung**: Formatierung und Struktur der Fallstudien in allen sieben Beispielen vereinheitlicht
- **Umfassende Abdeckung**: Die Fallstudien umfassen jetzt Szenarien aus den Bereichen Unternehmen, Entwicklerproduktivität und Ökosystementwicklung
- **Strategische Positionierung**: Stärkerer Fokus auf MCP als grundlegende Plattform für die Bereitstellung agentischer Systeme
- **Integration von Ressourcen**: Zusätzliche Ressourcen aktualisiert und um den Link zu GitHub MCP Registry ergänzt

## 15. September 2025

### Erweiterung fortgeschrittener Themen – benutzerdefinierte Transporte und Context Engineering

#### Benutzerdefinierte MCP-Transporte (05-AdvancedTopics/mcp-transport/) – Neuer Leitfaden zur fortgeschrittenen Implementierung
- **README.md**: Vollständiger Implementierungsleitfaden für benutzerdefinierte MCP-Transportmechanismen
  - **Azure Event Grid-Transport**: Umfassende Implementierung eines serverlosen, ereignisgesteuerten Transports
    - C#, TypeScript- und Python-Beispiele mit Azure Functions-Integration
    - Muster ereignisgesteuerter Architekturen für skalierbare MCP-Lösungen
    - Webhook-Empfänger und nachrichtenbasierte Verarbeitung per Push
  - **Azure Event Hubs-Transport**: Implementierung eines Streaming-Transports mit hohem Durchsatz
    - Echtzeit-Streaming-Funktionen für Szenarien mit geringer Latenz
    - Partitionierungsstrategien und Checkpoint-Verwaltung
    - Nachrichtenbündelung und Leistungsoptimierung
  - **Muster für die Unternehmensintegration**: Produktionsreife Architekturbeispiele
    - Verteilte MCP-Verarbeitung über mehrere Azure Functions hinweg
    - Hybride Transportarchitekturen, die mehrere Transporttypen kombinieren
    - Strategien für Nachrichtendauerhaftigkeit, Zuverlässigkeit und Fehlerbehandlung
  - **Sicherheit und Überwachung**: Azure Key Vault-Integration und Beobachtbarkeitsmuster
    - Authentifizierung mit verwalteten Identitäten und Zugriffsrechte nach dem Prinzip der geringsten Berechtigung
    - Application Insights-Telemetrie und Leistungsüberwachung
    - Circuit Breaker und Fehlertoleranzmuster
  - **Testframeworks**: Umfassende Teststrategien für benutzerdefinierte Transporte
    - Unit-Tests mit Test-Doubles und Mocking-Frameworks
    - Integrationstests mit Azure Test Containers
    - Überlegungen zu Leistungs- und Lasttests

#### Context Engineering (05-AdvancedTopics/mcp-contextengineering/) – Entstehendes KI-Fachgebiet
- **README.md**: Umfassende Betrachtung von Context Engineering als entstehendem Fachgebiet
  - **Grundprinzipien**: Vollständige gemeinsame Nutzung des Kontexts, Bewusstsein für Handlungsentscheidungen und Verwaltung des Kontextfensters
  - **Ausrichtung am MCP-Protokoll**: Wie das MCP-Design Herausforderungen des Context Engineering adressiert
    - Begrenzungen des Kontextfensters und Strategien für schrittweises Laden
    - Bestimmung der Relevanz und dynamischer Kontextabruf
    - Multimodale Kontextverarbeitung und Sicherheitsaspekte
  - **Implementierungsansätze**: Architekturen mit einem Thread gegenüber Multi-Agenten-Architekturen
    - Techniken zur Aufteilung und Priorisierung des Kontexts
    - Strategien für schrittweises Laden und Komprimieren des Kontexts
    - Geschichtete Kontextansätze und Optimierung des Abrufs
  - **Messrahmen**: Entstehende Kennzahlen zur Bewertung der Kontexteffektivität
    - Überlegungen zu Eingabeeffizienz, Leistung, Qualität und Benutzererfahrung
    - Experimentelle Ansätze zur Kontextoptimierung
    - Methoden zur Fehleranalyse und Verbesserung

#### Aktualisierungen der Lehrplannavigation (README.md)
- **Verbesserte Modulstruktur**: Lehrplantabelle aktualisiert und um neue fortgeschrittene Themen ergänzt
  - Context Engineering hinzugefügt (5.14) und benutzerdefinierte Transporte (5.15) Einträge
  - Einheitliche Formatierung und Navigationslinks in allen Modulen
  - Beschreibungen aktualisiert, um den aktuellen Inhaltsumfang widerzuspiegeln

### Verbesserungen der Verzeichnisstruktur
- **Vereinheitlichung der Benennung**: „mcp transport“ in „mcp-transport“ umbenannt, um die Benennung an andere Ordner für fortgeschrittene Themen anzupassen
- **Inhaltsorganisation**: Alle Ordner unter 05-AdvancedTopics folgen jetzt einem einheitlichen Benennungsmuster (mcp-[topic])

### Verbesserungen der Dokumentationsqualität
- **Ausrichtung an der MCP-Spezifikation**: Alle neuen Inhalte beziehen sich auf die aktuelle MCP Specification 2025-06-18
- **Beispiele in mehreren Sprachen**: Umfassende Codebeispiele in C#, TypeScript und Python
- **Unternehmensfokus**: Durchgehend produktionsreife Muster und Azure-Cloud-Integration
- **Visuelle Dokumentation**: Mermaid-Diagramme zur Visualisierung von Architektur und Abläufen

## 18. August 2025

### Umfassende Aktualisierung der Dokumentation – MCP-Standards 2025-06-18

#### Bewährte MCP-Sicherheitspraktiken (02-Security/) – Vollständige Modernisierung
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Vollständig überarbeitet und an MCP Specification 2025-06-18 ausgerichtet
  - **Verbindliche Anforderungen**: Ausdrückliche MUST-/und MUST NOT-Anforderungen aus der offiziellen Spezifikation mit klaren visuellen Kennzeichnungen hinzugefügt
  - **12 zentrale Sicherheitspraktiken**: Von einer Liste mit 15 Punkten zu umfassenden Sicherheitsbereichen umstrukturiert
    - Tokensicherheit und Authentifizierung mit Integration externer Identitätsanbieter
    - Sitzungsverwaltung und Transportsicherheit mit kryptografischen Anforderungen
    - Schutz vor KI-spezifischen Bedrohungen mit Integration von Microsoft Prompt Shields
    - Zugriffskontrolle und Berechtigungen nach dem Prinzip der geringsten Berechtigung
    - Inhaltssicherheit und Überwachung mit Integration von Azure Content Safety
    - Supply-Chain-Sicherheit mit umfassender Komponentenprüfung
    - OAuth-Sicherheit und Verhinderung des Confused-Deputy-Problems mit PKCE-Implementierung
    - Reaktion auf Sicherheitsvorfälle und Wiederherstellung mit Automatisierungsfunktionen
    - Compliance und Governance mit regulatorischer Ausrichtung
    - Erweiterte Sicherheitskontrollen mit Zero-Trust-Architektur
    - Integration des Microsoft-Sicherheitsökosystems mit umfassenden Lösungen
    - Kontinuierliche Weiterentwicklung der Sicherheit mit adaptiven Praktiken
  - **Microsoft-Sicherheitslösungen**: Erweiterte Integrationsanleitungen für Prompt Shields, Azure Content Safety, Entra ID und GitHub Advanced Security
  - **Implementierungsressourcen**: Umfassende Ressourcenlinks nach offizieller MCP-Dokumentation, Microsoft-Sicherheitslösungen, Sicherheitsstandards und Implementierungsleitfäden kategorisiert

#### Erweiterte Sicherheitskontrollen (02-Security/) – Implementierung in Unternehmen
- **MCP-SECURITY-CONTROLS-2025.md**: Vollständig überarbeitet und um ein Sicherheitsframework für Unternehmen erweitert
  - **9 umfassende Sicherheitsbereiche**: Von grundlegenden Kontrollen zu einem detaillierten Unternehmensframework erweitert
    - Erweiterte Authentifizierung und Autorisierung mit Microsoft Entra ID-Integration
    - Tokensicherheit und Schutz vor Token-Passthrough mit umfassender Validierung
    - Sicherheitskontrollen für Sitzungen mit Schutz vor Sitzungshijacking
    - KI-spezifische Sicherheitskontrollen mit Schutz vor Prompt-Injection und Tool-Poisoning
    - Verhinderung von Confused-Deputy-Angriffen mit OAuth-Proxy-Sicherheit
    - Sicherheit der Toolausführung mit Sandboxing und Isolation
    - Supply-Chain-Sicherheitskontrollen mit Überprüfung von Abhängigkeiten
    - Überwachungs- und Erkennungskontrollen mit SIEM-Integration
    - Reaktion auf Sicherheitsvorfälle und Wiederherstellung mit Automatisierungsfunktionen
  - **Implementierungsbeispiele**: Detaillierte YAML-Konfigurationsblöcke und Codebeispiele hinzugefügt
  - **Integration von Microsoft-Lösungen**: Umfassende Abdeckung von Azure-Sicherheitsdiensten, GitHub Advanced Security und Verwaltung von Unternehmensidentitäten

#### Sicherheit fortgeschrittener Themen (05-AdvancedTopics/mcp-security/) – Produktionsreife Implementierung
- **README.md**: Vollständig für die Implementierung von Unternehmenssicherheit überarbeitet
  - **Ausrichtung an der aktuellen Spezifikation**: Auf MCP Specification 2025-06-18 mit verbindlichen Sicherheitsanforderungen aktualisiert
  - **Erweiterte Authentifizierung**: Microsoft Entra ID-Integration mit umfassenden Beispielen für .NET und Java Spring Security
  - **Integration von KI-Sicherheit**: Implementierung von Microsoft Prompt Shields und Azure Content Safety mit detaillierten Python-Beispielen
  - **Erweiterte Bedrohungsabwehr**: Umfassende Implementierungsbeispiele für
    - Verhinderung von Confused-Deputy-Angriffen mit PKCE und Validierung der Benutzereinwilligung
    - Verhinderung von Token-Passthrough mit Zielgruppenvalidierung und sicherer Tokenverwaltung
    - Verhinderung von Sitzungshijacking mit kryptografischer Bindung und Verhaltensanalyse
  - **Integration von Unternehmenssicherheit**: Überwachung mit Azure Application Insights, Pipelines zur Bedrohungserkennung und Supply-Chain-Sicherheit
  - **Implementierungscheckliste**: Klare Unterscheidung zwischen verbindlichen und empfohlenen Sicherheitskontrollen sowie Vorteile des Microsoft-Sicherheitsökosystems

### Dokumentationsqualität und Ausrichtung an Standards
- **Spezifikationsreferenzen**: Alle Referenzen auf die aktuelle MCP Specification 2025-06-18 aktualisiert
- **Microsoft-Sicherheitsökosystem**: Integrationsanleitungen in der gesamten Sicherheitsdokumentation erweitert
- **Praktische Implementierung**: Detaillierte Codebeispiele in .NET, Java und Python mit Mustern für Unternehmen hinzugefügt
- **Organisation der Ressourcen**: Umfassende Kategorisierung offizieller Dokumentation, Sicherheitsstandards und Implementierungsleitfäden
- **Visuelle Kennzeichnungen**: Klare Kennzeichnung verbindlicher Anforderungen gegenüber empfohlenen Praktiken


#### Kernkonzepte (01-CoreConcepts/) – Vollständige Modernisierung
- **Aktualisierung der Protokollversion**: Referenz auf die aktuelle MCP Specification 2025-06-18 mit datumsbasierter Versionierung aktualisiert (Format JJJJ-MM-TT)
- **Überarbeitung der Architektur**: Beschreibungen von Hosts, Clients und Servern erweitert, damit sie den aktuellen MCP-Architekturmuster entsprechen
  - Hosts sind nun klar als KI-Anwendungen definiert, die mehrere MCP-Clientverbindungen koordinieren
  - Clients werden als Protokollverbindungen beschrieben, die Eins-zu-eins-Beziehungen zu Servern aufrechterhalten
  - Serverbeschreibungen um lokale und entfernte Bereitstellungsszenarien erweitert
- **Neustrukturierung der Primitiven**: Server- und Client-Primitive vollständig überarbeitet
  - Server-Primitive: Ressourcen (Datenquellen), Prompts (Vorlagen), Tools (ausführbare Funktionen) mit ausführlichen Erläuterungen und Beispielen
  - Client-Primitive: Sampling (LLM-Vervollständigungen), Elicitation (Benutzereingaben), Logging (Debugging/Überwachung)
  - Mit den aktuellen Mustern für Erkennung (`*/list`), Abruf (`*/get`)und Ausführung (`*/call`) aktualisiert
- **Protokollarchitektur**: Zweischichtiges Architekturmodell eingeführt
  - Datenebene: JSON-RPC-2.0-Grundlage mit Lebenszyklusverwaltung und Primitiven
  - Transportschicht: STDIO (lokal) und Streamable HTTP mit SSE (entfernt) Transportmechanismen
- **Sicherheitsframework**: Umfassende Sicherheitsprinzipien, darunter ausdrückliche Benutzereinwilligung, Datenschutz, sichere Toolausführung und Sicherheit der Transportschicht
- **Kommunikationsmuster**: Protokollnachrichten aktualisiert, um Abläufe für Initialisierung, Erkennung, Ausführung und Benachrichtigung darzustellen
- **Codebeispiele**: Mehrsprachige Beispiele aktualisiert (.NET, Java, Python, JavaScript) um aktuelle MCP-SDK-Muster widerzuspiegeln

#### Sicherheit (02-Security/) – Umfassende Sicherheitsüberarbeitung  
- **Ausrichtung an Standards**: Vollständige Ausrichtung an den Sicherheitsanforderungen von MCP Specification 2025-06-18
- **Weiterentwicklung der Authentifizierung**: Entwicklung von benutzerdefinierten OAuth-Servern hin zur Delegierung an externe Identitätsanbieter dokumentiert (Microsoft Entra ID)
- **KI-spezifische Bedrohungsanalyse**: Abdeckung moderner KI-Angriffsvektoren erweitert
  - Detaillierte Szenarien für Prompt-Injection-Angriffe mit Beispielen aus der Praxis
  - Mechanismen für Tool-Poisoning und Angriffsmuster vom Typ „Rug Pull“
  - Vergiftung des Kontextfensters und Angriffe zur Modellverwirrung
- **Microsoft-KI-Sicherheitslösungen**: Umfassende Abdeckung des Microsoft-Sicherheitsökosystems
  - AI Prompt Shields mit fortschrittlichen Erkennungs-, Spotlighting- und Trennzeichentechniken
  - Integrationsmuster für Azure Content Safety
  - GitHub Advanced Security zum Schutz der Lieferkette
- **Erweiterte Bedrohungsabwehr**: Detaillierte Sicherheitskontrollen für
  - Sitzungshijacking mit MCP-spezifischen Angriffsszenarien und Anforderungen an kryptografische Sitzungs-IDs
  - Confused-Deputy-Probleme in MCP-Proxy-Szenarien mit ausdrücklichen Einwilligungsanforderungen
  - Schwachstellen beim Token-Passthrough mit verbindlichen Validierungskontrollen
- **Supply-Chain-Sicherheit**: Abdeckung der KI-Lieferkette erweitert, einschließlich Basismodellen, Embedding-Diensten, Kontextanbietern und APIs von Drittanbietern
- **Sicherheit der Grundlagen**: Integration in Sicherheitsmuster für Unternehmen erweitert, darunter Zero-Trust-Architektur und das Microsoft-Sicherheitsökosystem
- **Organisation der Ressourcen**: Umfassende Ressourcenlinks nach Typ kategorisiert (Offizielle Dokumentation, Standards, Forschung, Microsoft-Lösungen, Implementierungsleitfäden)

### Verbesserungen der Dokumentationsqualität
- **Strukturierte Lernziele**: Lernziele mit konkreten, umsetzbaren Ergebnissen erweitert 
- **Querverweise**: Links zwischen verwandten Themen zu Sicherheit und Kernkonzepten hinzugefügt
- **Aktuelle Informationen**: Alle Datumsangaben und Spezifikationslinks auf aktuelle Standards aktualisiert
- **Implementierungsleitlinien**: In beiden Abschnitten konkrete, umsetzbare Implementierungsrichtlinien ergänzt

## 16. Juli 2025

### Verbesserungen an README und Navigation
- Die Lehrplannavigation in README.md vollständig neu gestaltet
- Ersetzt `<details>` Tags durch ein barriereärmeres tabellenbasiertes Format
- Alternative Layoutoptionen im neuen Ordner „alternative_layouts“ erstellt
- Navigationsbeispiele im Karten-, Registerkarten- und Akkordeonstil hinzugefügt
- Repository-Strukturabschnitt aktualisiert und um alle aktuellen Dateien ergänzt
- Abschnitt „So verwenden Sie diesen Lehrplan“ mit klaren Empfehlungen erweitert
- Links zur MCP-Spezifikation aktualisiert, sodass sie auf die richtigen URLs verweisen
- Abschnitt „Context Engineering“ hinzugefügt (5.14) zur Lehrplanstruktur

### Aktualisierungen des Studienleitfadens
- Studienleitfaden vollständig überarbeitet und an die aktuelle Repository-Struktur angepasst
- Neue Abschnitte zu MCP-Clients und -Tools sowie beliebten MCP-Servern hinzugefügt
- Visuelle Lehrplanübersicht aktualisiert, damit alle Themen korrekt dargestellt werden
- Beschreibungen der fortgeschrittenen Themen erweitert, um alle Spezialgebiete abzudecken
- Abschnitt „Fallstudien“ aktualisiert, damit er die tatsächlichen Beispiele widerspiegelt
- Dieses umfassende Änderungsprotokoll hinzugefügt

### Beiträge der Community (06-CommunityContributions/)
- Detaillierte Informationen zu MCP-Servern für die Bilderstellung hinzugefügt
- Umfassenden Abschnitt zur Verwendung von Claude in VSCode hinzugefügt
- Einrichtungs- und Verwendungshinweise für den Cline-Terminalclient hinzugefügt
- MCP-Clientabschnitt aktualisiert, sodass alle beliebten Clientoptionen enthalten sind
- Beitragsbeispiele mit genaueren Codebeispielen erweitert

### Fortgeschrittene Themen (05-AdvancedTopics/)
- Alle Ordner für Spezialthemen mit einheitlicher Benennung organisiert
- Materialien und Beispiele zu Context Engineering hinzugefügt
- Dokumentation zur Integration von Foundry-Agenten hinzugefügt
- Dokumentation zur Sicherheitsintegration mit Entra ID erweitert

## 11. Juni 2025

### Erste Erstellung
- Erste Version des MCP-for-Beginners-Lehrplans veröffentlicht
- Grundstruktur für alle 10 Hauptabschnitte erstellt
- Visuelle Lehrplanübersicht zur Navigation implementiert
- Erste Beispielprojekte in mehreren Programmiersprachen hinzugefügt

### Erste Schritte (03-GettingStarted/)
- Erste Beispiele für Serverimplementierungen erstellt
- Anleitungen zur Cliententwicklung hinzugefügt
- Anleitungen zur Integration von LLM-Clients aufgenommen
- Dokumentation zur VS-Code-Integration hinzugefügt
- Server-Sent Events implementiert (SSE) Serverbeispiele

### Kernkonzepte (01-CoreConcepts/)
- Detaillierte Erläuterung der Client-Server-Architektur hinzugefügt
- Dokumentation zu den wichtigsten Protokollkomponenten erstellt
- Nachrichtenmuster in MCP dokumentiert

## 23. Mai 2025

### Repository-Struktur
- Repository mit einer grundlegenden Ordnerstruktur initialisiert
- README-Dateien für jeden Hauptabschnitt erstellt
- Übersetzungsinfrastruktur eingerichtet
- Bildmaterial und Diagramme hinzugefügt

### Dokumentation
- Erste README.md mit einem Überblick über den Lehrplan erstellt
- Hinzugefügt: CODE_OF_CONDUCT.md und SECURITY.md
- SUPPORT.md mit Hinweisen zur Suche nach Unterstützung eingerichtet
- Vorläufige Struktur des Studienleitfadens erstellt

## 15. April 2025

### Planung und Rahmenkonzept
- Erste Planung des MCP-for-Beginners-Lehrplans
- Lernziele und Zielgruppe festgelegt
- Struktur des Lehrplans mit 10 Abschnitten skizziert
- Konzeptionellen Rahmen für Beispiele und Fallstudien entwickelt
- Erste Prototypbeispiele für zentrale Konzepte erstellt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->