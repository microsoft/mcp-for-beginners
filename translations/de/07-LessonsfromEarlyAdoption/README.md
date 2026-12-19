# Erkenntnisse aus der frühen Einführung

[![Video mit Erkenntnissen von frühen MCP-Anwendern](../../../translated_images/de/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Verwende die unten aufgeführte versionierte Quelle, wenn im Video ältere SDK-Syntax gezeigt wird.

MCP standardisiert den Zugriff auf Werkzeuge, Ressourcen und Prompts. Es wählt kein
Modell aus, setzt keine Branchenvorschriften durch und macht die Aktionen eines Werkzeugs nicht automatisch sicher.
Dieses Modul unterscheidet **veranschaulichende Lernszenarien** von **dokumentierten
externen Projekten**, und setzt die Szenarien anschließend in eine lokal ausführbare Anwendung um.

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Fortgeschrittene, mit anfängerfreundlichen Erläuterungen. **Dauer:** 20–40 Minuten
für die Kernlektion und die lokale Übung, ohne Einrichtung und Downloads. Die
optionalen Projekte dauern länger.

## Bevor du beginnst

Fahre fort mit [Modul 06: Community und Beiträge](../06-CommunityContributions/README.md).
Sieh dir die Konzepte noch einmal an und vergewissere dich, dass du weißt, wie Host, Client, Server, Werkzeug, Ressource und
Prompt zusammenspielen.
Falls dir diese Konzepte nicht vertraut sind, sieh dir noch einmal [Grundlegende Konzepte](../01-CoreConcepts/README.md).
Für die lokale Übung brauchst du Python und ein Terminal; die
[Einrichtungsanleitung](samples/python/README.md) führt die Versionen auf. Ein Cloud-
Konto oder echte Kundendaten sind nicht erforderlich.

In dieser Lektion ist ein **Fixture** ein fester Testdatensatz, **Modell-Routing** bezeichnet
die Auswahl des Modellanbieters, der eine Anfrage verarbeitet, und **Autorisierung** bezeichnet
die Prüfung, ob eine Identität eine Aktion ausführen darf.
Ein **SDK** ist ein Software Development Kit, ein **Schema** beschreibt die Struktur von
Daten, und ein **Transport** überträgt Nachrichten zwischen Client und Server.
**JSON-RPC** ist das Nachrichtenformat, das MCP für Anfragen, Antworten und
Benachrichtigungen verwendet; **Metadaten** sind zusätzliche Informationen, die einer Nachricht beigefügt werden.
Ein **Cache** speichert Ergebnisse vorübergehend zur Wiederverwendung; ein **Mandant** ist eine
Organisation oder ein anderer isolierter Kunde.

Folge diesem Ablauf: Führe den lokalen Client aus, lies die drei Szenarien, überprüfe dein
Verständnis und entscheide dann, ob du dir den
[Leitfaden zu Microsoft-Servern](microsoft-mcp-servers.md)ansehen möchtest. Der Leitfaden ist ein optionaler
Abzweig, bevor du mit [Modul 10: MCP-Workflows erstellen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Lernziele

Am Ende dieses Moduls kannst du:

- Anforderungen für Integrationen in Kundenservice, Gesundheitswesen und Finanzwesen analysieren.
- Eine MCP-Anwendung mit Werkzeugen, Ressourcen und Prompts erstellen und testen.
- Protokollfunktionen von Host-, Anbieter- und Autorisierungsrichtlinien unterscheiden.
- Eine externe Implementierung anhand von Quellen und ausführbaren Nachweisen bewerten.
- Experimente für Routing, Prompt-Verwaltung und überprüfte Generierung konzipieren.

## Die Lernanwendung ausführen

Beginne mit dem [Python-Beispiel](samples/python/README.md). Es verwendet ausschließlich das offizielle
`mcp==2.3.0` SDK und synthetische Daten. Konto, API-Schlüssel, Modelldownload,
Patientenakte, Datenbank oder kostenpflichtige Ressource sind nicht erforderlich.

Der [Server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) stellt drei schreibgeschützte Werkzeuge, eine Ressource
und einen Prompt bereit. Der [Client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) startet diesen Server über die
Standardeingabe und -ausgabe (stdio)und entdeckt dessen Funktionen, bevor er jede
Funktion aufruft. Folge der README des Beispiels, um es einmal auszuführen, und lass dann die JSON-Ausgabe beim Lesen der folgenden Szenarien geöffnet. Falls die Erkennung mit einer Zeitüberschreitung abbricht, sieh im Abschnitt zur Fehlerbehebung des Beispiels nach und verwende die dort aufgeführten erwarteten Werte, um dich mit den Konzepten vertraut zu machen, während du den Fehler untersuchst.
sieh im Abschnitt zur Fehlerbehebung des Beispiels nach und verwende die dort aufgeführten erwarteten Werte, um dich mit den Konzepten vertraut zu machen, während du den Fehler untersuchst.
während du den Fehler untersuchst.
während du den Fehler untersuchst.

Eine einzige ausführbare Sprache sorgt dafür, dass sich die Fachlektionen vergleichen lassen. Für andere Sprachen kannst du dir die funktionierenden Implementierungen im versionierten
ansehen.
[C# Beispiel](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
und [Java-Beispiel](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Dabei handelt es sich um separate Artefakte aus Modul 04, nicht um C-#/Java-Implementierungen der
Szenarien aus Modul 07.

### Änderungen am Protokoll

Das [Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
beschreibt die Änderungen, die für diese Beispiele relevant sind. Das SDK verarbeitet die Protokollnachrichten, sodass sich der Anwendungscode auf die Werkzeuge und Daten konzentrieren kann.
beschreibt die Änderungen, die für diese Beispiele relevant sind. Das SDK verarbeitet die Protokollnachrichten, sodass sich der Anwendungscode auf die Werkzeuge und Daten konzentrieren kann.

- Moderne Anfragen sind in sich abgeschlossen; sie erfordern keinen
  `initialize`/`notifications/initialized` Handshake oder Sitzungszustand auf Protokollebene.
- `server/discover` gibt unterstützte Versionen und Funktionen bekannt.
- Jede Anfrage enthält die Protokollversion und die Clientfunktionen in `_meta`.
  Ergebnisse enthalten `resultType` zur Angabe ihres Typs. Bei zwischenspeicherbaren Ergebnissen
  `ttlMs` die Aktualisierungszeit in Millisekunden an und `cacheScope` gibt an,
  ob eine Antwort öffentlich oder privat sein soll.
- Fehlende Ressourcen verwenden JSON-RPC `-32602`; nicht unterstützte Überarbeitungen verwenden `-32022`.
- Streamable-HTTP-Anfragen erfordern `Mcp-Method` und, sofern zutreffend, `Mcp-Name`.
  Dieses Beispiel verwendet stdio und **testet weder HTTP-Header noch entfernte Autorisierung**.
- Neue Anwendungen sollten die veralteten Funktionen Roots, Sampling oder Logging nicht übernehmen.
  Führe Aufrufe an Modellanbieter in der Anwendung und stdio-Diagnoseausgaben auf stderr aus.

Das SDK verarbeitet die Nachrichtenhüllen. Python `Client(mode="2026-07-28")` allein ist kein
Nachweis der Erkennung: Dieser Modus legt lokal ein Erkennungsergebnis an. Das Beispiel
sendet die Erkennungsanfrage explizit an den Unterprozess und übernimmt die validierte Antwort.
Das SDK unterstützt möglicherweise auch ältere Clients; dies ist kein Beispiel für die Ablehnung veralteter Versionen.

## Drei veranschaulichende Szenarien

Dies sind **erfundene Trainingsszenarien**, und keine Berichte über namentlich genannte oder anonyme
Kunden. Sie belegen weder eine gemessene Kostensenkung noch klinische Verbesserungen, eine höhere Bereitstellungsgeschwindigkeit oder eine Compliance-Zertifizierung.
Kunden. Sie belegen weder eine gemessene Kostensenkung noch klinische Verbesserungen, eine höhere Bereitstellungsgeschwindigkeit oder eine Compliance-Zertifizierung.

### Szenario 1: Kundenservice in Unternehmen

**Problem:** Verschiedene Supportteams wünschen sich einheitliche Antworten und möchten zugleich mit unterschiedlichen Modellanbietern experimentieren. Gemeinsames Wissen sollte weder von den Trainingsdaten eines Modells abhängen noch dem Modell erlauben, Kundenkonten zu ändern.
von den Trainingsdaten eines Modells abhängen noch dem Modell erlauben, Kundenkonten zu ändern.
von den Trainingsdaten eines Modells abhängen noch dem Modell erlauben, Kundenkonten zu ändern.

**Anwendungsdesign:** Stelle genehmigte Supportartikel über ein schreibgeschütztes Werkzeug bereit,
mache ihre Überarbeitungen sichtbar und stelle einen wiederverwendbaren Prüf-Prompt bereit. Der Host wählt das Modell aus und legt dem Prüfer den Antwortentwurf vor. Ein separates Werkzeug zum Verfassen von Tickets benötigt, falls es später hinzugefügt wird, eine eigene Autorisierungs- und Bestätigungsrichtlinie; ein Prompt, der um Zustimmung bittet, ist kein Durchsetzungsmechanismus.
mache ihre Überarbeitungen sichtbar und stelle einen wiederverwendbaren Prüf-Prompt bereit. Der Host wählt das Modell aus und legt dem Prüfer den Antwortentwurf vor. Ein separates Werkzeug zum Verfassen von Tickets benötigt, falls es später hinzugefügt wird, eine eigene Autorisierungs- und Bestätigungsrichtlinie; ein Prompt, der um Zustimmung bittet, ist kein Durchsetzungsmechanismus.
mache ihre Überarbeitungen sichtbar und stelle einen wiederverwendbaren Prüf-Prompt bereit. Der Host wählt das Modell aus und legt dem Prüfer den Antwortentwurf vor. Ein separates Werkzeug zum Verfassen von Tickets benötigt, falls es später hinzugefügt wird, eine eigene Autorisierungs- und Bestätigungsrichtlinie; ein Prompt, der um Zustimmung bittet, ist kein Durchsetzungsmechanismus.
mache ihre Überarbeitungen sichtbar und stelle einen wiederverwendbaren Prüf-Prompt bereit. Der Host wählt das Modell aus und legt dem Prüfer den Antwortentwurf vor. Ein separates Werkzeug zum Verfassen von Tickets benötigt, falls es später hinzugefügt wird, eine eigene Autorisierungs- und Bestätigungsrichtlinie; ein Prompt, der um Zustimmung bittet, ist kein Durchsetzungsmechanismus.

**Probiere es aus:** Suche in der Client-Ausgabe nach `support`. Der Client ruft
`lookup_support_article` auf mit `topic="billing"`.
Das Ergebnis enthält den Artikel `KB-DEMO-001`, seine Überarbeitung, feste Hinweise und
`requires_human_review=true`. Das `account_access` Thema warnt davor, nach Passwörtern oder Zugriffstoken zu fragen. Unbekannte Themen führen zu expliziten Werkzeugfehlern.
Thema warnt davor, nach Passwörtern oder Zugriffstoken zu fragen. Unbekannte Themen führen zu expliziten Werkzeugfehlern.

Der `review_support_response` Prompt enthält den ausgewählten Artikel und dessen Überarbeitung.
Das Abrufen eines Prompts führt kein Modell aus und sendet keine Kundenantwort. Die
`training://scenarios` Ressource beschreibt den festen Datensatz und die Datengrenze.

**Lektion:** MCP standardisiert die Schnittstelle zu genehmigtem Kontext. Modell-Routing,
Speicherung von Anmeldedaten, Cache-Isolierung, Durchsetzung von Prüfungen und Berechtigungen für das Ticketsystem
bleiben in der Verantwortung der Anwendung. Werkzeugannotationen sind Hinweise,
keine Zugriffskontrollen.

**Entwurfsübung:** Schlage einen Cache-Schlüssel vor, der Mandant, Artikelüberarbeitung,
Autorisierungskontext und Modellkonfiguration enthält. Erkläre, wie der Widerruf des Zugriffs zwischengespeicherte Antworten ungültig macht. Speichere Kundentext nicht im Cache, nur weil zwei Anfragen ähnlich aussehen.
Autorisierungskontext und Modellkonfiguration enthält. Erkläre, wie der Widerruf des Zugriffs zwischengespeicherte Antworten ungültig macht. Speichere Kundentext nicht im Cache, nur weil zwei Anfragen ähnlich aussehen.
Autorisierungskontext und Modellkonfiguration enthält. Erkläre, wie der Widerruf des Zugriffs zwischengespeicherte Antworten ungültig macht. Speichere Kundentext nicht im Cache, nur weil zwei Anfragen ähnlich aussehen.

**Messen, bevor du Verbesserungen behauptest:** Verwende für jeden Anbieter dieselben synthetischen Fragen und
dieselbe Bewertungsrubrik. Erfasse die Antwortkorrektheit, Quellenangaben, Latenz, Tokenanzahl und tatsächlichen Preisgrundlagen getrennt. Das Beispiel führt keine Modellaufrufe aus und liefert daher keine Belege zu Modellkosten oder Antwortqualität.
dieselbe Bewertungsrubrik. Erfasse die Antwortkorrektheit, Quellenangaben, Latenz, Tokenanzahl und tatsächlichen Preisgrundlagen getrennt. Das Beispiel führt keine Modellaufrufe aus und liefert daher keine Belege zu Modellkosten oder Antwortqualität.
dieselbe Bewertungsrubrik. Erfasse die Antwortkorrektheit, Quellenangaben, Latenz, Tokenanzahl und tatsächlichen Preisgrundlagen getrennt. Das Beispiel führt keine Modellaufrufe aus und liefert daher keine Belege zu Modellkosten oder Antwortqualität.

### Szenario 2: Medizinische Referenzen und menschliche Prüfung

**Problem:** Ein klinisches Team möchte das Prüfen KI-generierter Zusammenfassungen üben,
ohne Patientendaten offenzulegen oder das Abrufen von Referenzen mit einer Diagnose zu verwechseln.

**Anwendungsdesign:** Beginne mit einem festen fiktiven Fall und eindeutiger Herkunftsangabe.
Eine echte Bereitstellung würde Identitätsprüfung, Autorisierung auf Aktenebene,
Zugriff nach dem Erforderlichkeitsprinzip, Aufbewahrungsregeln und angemessen geschützte Prüfereignisse erfordern. Eine Gesundheitsorganisation muss geltende rechtliche, klinische und vertragliche Anforderungen unabhängig bewerten; eine SDK-Einstellung kann keine HIPAA-Konformität bescheinigen.
Zugriff nach dem Erforderlichkeitsprinzip, Aufbewahrungsregeln und angemessen geschützte Prüfereignisse erfordern. Eine Gesundheitsorganisation muss geltende rechtliche, klinische und vertragliche Anforderungen unabhängig bewerten; eine SDK-Einstellung kann keine HIPAA-Konformität bescheinigen.
Zugriff nach dem Erforderlichkeitsprinzip, Aufbewahrungsregeln und angemessen geschützte Prüfereignisse erfordern. Eine Gesundheitsorganisation muss geltende rechtliche, klinische und vertragliche Anforderungen unabhängig bewerten; eine SDK-Einstellung kann keine HIPAA-Konformität bescheinigen.
Zugriff nach dem Erforderlichkeitsprinzip, Aufbewahrungsregeln und angemessen geschützte Prüfereignisse erfordern. Eine Gesundheitsorganisation muss geltende rechtliche, klinische und vertragliche Anforderungen unabhängig bewerten; eine SDK-Einstellung kann keine HIPAA-Konformität bescheinigen.

**Probiere es aus:** Suche `healthcare` in der Client-Ausgabe. Der Client ruft
`get_training_case` auf mit `case_id="DEMO-001"` und gibt einen
fiktiven Arbeitsablauf und drei Prüfschritte zurück: das Fixture bestätigen, mit einer genehmigten Quelle vergleichen und für die Interpretation eine qualifizierte klinische Prüfung einholen.
fiktiven Arbeitsablauf und drei Prüfschritte zurück: das Fixture bestätigen, mit einer genehmigten Quelle vergleichen und für die Interpretation eine qualifizierte klinische Prüfung einholen.
Es akzeptiert keine Symptome, Krankengeschichte, Patientenkennung oder beliebige Abfrage.
Andere Fall-IDs und fehlende Pflichtargumente führen zu Fehlern.

**Lektion:** Lege die Datengrenze fest, bevor du eine elektronische Patientenakte
(EHR) anbindest. Dieses Beispiel ruft eine Trainingsreferenz ab; es
stellt keine Diagnose, empfiehlt keine Behandlung, integriert keine EHR und weist keine klinische Wirksamkeit nach.
stellt keine Diagnose, empfiehlt keine Behandlung, integriert keine EHR und weist keine klinische Wirksamkeit nach.

**Entwurfsübung:** Zeichne die Autorisierungsgrenze zwischen Host, MCP-
Server und EHR-Datenspeicher. Entscheide, an welcher Stelle der Zugriff der anfragenden Fachkraft bei
jeder Anfrage **überprüft wird. Beschreibe nützliche Prüfereignisse, ohne**. Patiententext in Diagnoseprotokollen abzulegen.
Patiententext in Diagnoseprotokollen abzulegen.

**Messen, bevor du Verbesserungen behauptest:** Bewerte mit von Klinikern genehmigten synthetischen
Fixtures die Quellentreue und ausgelassene Informationen. Das Beispiel belegt weder klinische Sicherheit noch Wirksamkeit in der Praxis oder Rechtskonformität: Es wurden keine klinische Studie, echte Bereitstellung oder Compliance-Bewertung durchgeführt.
Fixtures die Quellentreue und ausgelassene Informationen. Das Beispiel belegt weder klinische Sicherheit noch Wirksamkeit in der Praxis oder Rechtskonformität: Es wurden keine klinische Studie, echte Bereitstellung oder Compliance-Bewertung durchgeführt.
Fixtures die Quellentreue und ausgelassene Informationen. Das Beispiel belegt weder klinische Sicherheit noch Wirksamkeit in der Praxis oder Rechtskonformität: Es wurden keine klinische Studie, echte Bereitstellung oder Compliance-Bewertung durchgeführt.

### Szenario 3: Finanzielle Risikoberechnung

**Problem:** Mehrere Abteilungen benötigen eine reproduzierbare Berechnung mit expliziten
Eingaben und nachvollziehbarer Formel statt ungeprüfter, vom Modell generierter Zahlen.

**Anwendungsdesign:** Führe deterministische Berechnungen im Anwendungscode aus.
Stelle begrenzte Eingaben und strukturierte Ausgaben über MCP bereit. Versioniere die Formel unabhängig vom Protokoll und bewahre genügend Herkunftsinformationen für die Prüfung auf.
Stelle begrenzte Eingaben und strukturierte Ausgaben über MCP bereit. Versioniere die Formel unabhängig vom Protokoll und bewahre genügend Herkunftsinformationen für die Prüfung auf.

**Probiere es aus:** Suche `finance` in der Client-Ausgabe. Der Client ruft
`estimate_demo_expected_loss` mit den folgenden Zeichenfolgenargumenten auf:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Die Demonstrationsformel lautet: Engagement multipliziert mit der Ausfallwahrscheinlichkeit, multipliziert mit eins minus der Rückgewinnungsquote. Der erwartete Verlust beträgt
USD. `"12.00"` USD.
Die Ausgabe enthält die Eingabezeichenfolgen, `formula_version="demo-el-v1"`,
`synthetic=true`, sowie den Hinweis, dass dies kein kalibriertes Risikomodell und keine Finanzberatung ist.
sowie den Hinweis, dass dies kein kalibriertes Risikomodell und keine Finanzberatung ist.

Beträge sind Dezimalzeichenfolgen von null bis `999999999.99`, mit höchstens zwei
Nachkommastellen. Wahrscheinlichkeiten und Rückgewinnungsquoten liegen zwischen null und eins und haben höchstens vier Nachkommastellen. Wissenschaftliche Notation, nicht endliche Werte und Werte außerhalb des zulässigen Bereichs werden abgewiesen.
Nachkommastellen. Wahrscheinlichkeiten und Rückgewinnungsquoten liegen zwischen null und eins und haben höchstens vier Nachkommastellen. Wissenschaftliche Notation, nicht endliche Werte und Werte außerhalb des zulässigen Bereichs werden abgewiesen.
Nachkommastellen. Wahrscheinlichkeiten und Rückgewinnungsquoten liegen zwischen null und eins und haben höchstens vier Nachkommastellen. Wissenschaftliche Notation, nicht endliche Werte und Werte außerhalb des zulässigen Bereichs werden abgewiesen. `Decimal` Die Berechnung mit
Fließkommazahlen vermeidet Rundungsabweichungen; der Endbetrag wird kaufmännisch auf Cent gerundet.

**Lektion:** Eine reproduzierbare Formel belegt weder Modellkalibrierung noch
Fairness, behördliche Genehmigung oder Eignung für Kreditvergabe oder Geldanlage.
Dafür sind unabhängige Nachweise und Governance erforderlich.

**Entwurfsübung:** Füge mithilfe synthetischer Fixtures eine zweite Formelversion hinzu.
Verlange eine explizite Versionsauswahl und Regressionstestfälle an Rundungsgrenzen.
Erkläre, wie ein Prüfer eine geänderte Formel von geänderten Eingaben unterscheiden könnte.

**Messen, bevor du Verbesserungen behauptest:** Überprüfe bekannte Ergebnisse, Grenzfälle
und das Verhalten bei der Zurückweisung. Die Tests prüfen die Rechen- und Transportlogik, nicht die Genauigkeit von Risikoprognosen, die Betrugserkennung oder die Einhaltung gesetzlicher Vorschriften.
und das Verhalten bei der Zurückweisung. Die Tests prüfen die Rechen- und Transportlogik, nicht die Genauigkeit von Risikoprognosen, die Betrugserkennung oder die Einhaltung gesetzlicher Vorschriften.

## Von dokumentierten externen Projekten lernen

Lies den [Leitfaden zu Microsoft MCP-Servern](microsoft-mcp-servers.md) zu Quellen,
Einrichtungsgrenzen und einem Kompatibilitätsstatus für jeden Server. Ein öffentliches Repository
oder eine zugängliche Webseite belegt keine `2026-07-28` Kompatibilität auf Protokollebene.

### Browserautomatisierung mit Playwright MCP

Die [Playwright-MCP-Quelle](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beschreibt Browserwerkzeuge, die strukturierte Barrierefreiheits-Snapshots verwenden.
Ein Barrierefreiheits-Snapshot stellt die zugänglichen Elemente einer Seite
und ihre Beziehungen als strukturierte Daten dar.
Verwende die Implementierung des Herausgebers, statt sie mit einer
erfundenen `createServer` API nachzubilden.

Verwende für ein Lernexperiment ein isoliertes Browserprofil und eine temporäre lokale Seite. Bitte zunächst um Navigation und Inspektion und vergleiche anschließend jeden generierten Test mit ausdrücklichen Assertions. Behandle Seiteninhalte als nicht vertrauenswürdige Eingaben.
Verwende für ein Lernexperiment ein isoliertes Browserprofil und eine temporäre lokale Seite. Bitte zunächst um Navigation und Inspektion und vergleiche anschließend jeden generierten Test mit ausdrücklichen Assertions. Behandle Seiteninhalte als nicht vertrauenswürdige Eingaben.
Verwende für ein Lernexperiment ein isoliertes Browserprofil und eine temporäre lokale Seite. Bitte zunächst um Navigation und Inspektion und vergleiche anschließend jeden generierten Test mit ausdrücklichen Assertions. Behandle Seiteninhalte als nicht vertrauenswürdige Eingaben.
Browserzugriff kann Anmeldedaten offenlegen und Schreibvorgänge ausführen; MCP selbst isoliert den Browser nicht und macht nicht jede Interaktion prüfbar.
Browserzugriff kann Anmeldedaten offenlegen und Schreibvorgänge ausführen; MCP selbst isoliert den Browser nicht und macht nicht jede Interaktion prüfbar.

Bevor du dich auf Playwright MCP verlässt, prüfe die unterstützten Protokollversionen und das Browserverhalten für die von dir verwendete Version; miss Produktivitätseffekte
getrennt.
getrennt.

### Azure MCP und Hosting sind unterschiedliche Themen

Die [Azure-MCP-README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beschreibt Werkzeuge für Azure-Dienste und separate Optionen für Remote-Hosting.
Azure MCP Server ist nicht gleichbedeutend mit verwaltetem Hosting für beliebige MCP-Anwendungen. Verwende dokumentierte Bereitstellungsvorlagen, wenn du eine Bereitstellung wählst;
Azure MCP Server ist nicht gleichbedeutend mit verwaltetem Hosting für beliebige MCP-Anwendungen. Verwende dokumentierte Bereitstellungsvorlagen, wenn du eine Bereitstellung wählst;
keine ausführbare `mcp.microsoft.com/v1` benutzerdefinierte Ressource ist Teil dieser Lektion.

Bestimme vor dem Verbinden eines Kontos für ein Experiment einen schreibgeschützten Vorgang und die dafür erforderliche Rolle mit den geringsten Berechtigungen. Aktiviere keine Schreibvorgänge, nur um den Katalog zu erkunden.
Bestimme vor dem Verbinden eines Kontos für ein Experiment einen schreibgeschützten Vorgang und die dafür erforderliche Rolle mit den geringsten Berechtigungen. Aktiviere keine Schreibvorgänge, nur um den Katalog zu erkunden.
Bestimme vor dem Verbinden eines Kontos für ein Experiment einen schreibgeschützten Vorgang und die dafür erforderliche Rolle mit den geringsten Berechtigungen. Aktiviere keine Schreibvorgänge, nur um den Katalog zu erkunden.

Prüfe den Zugriff auf Azure-Dienste, die Bereitstellung, die Identitätskonfiguration, Berechtigungsgrenzen der Cloud
und Protokollversionen in deiner eigenen Umgebung.

### NLWeb und Foundry

Die [NLWeb-README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
beschreibt dialogorientierte Website-Oberflächen, die strukturierte Webinhalte und eine an MCP gerichtete
Funktion verwenden. `ask` Sie stellt Proof-of-Concept-Implementierungen vor,
keine pauschale Garantie für jede Bereitstellung.

Das [alte experimentelle Foundry-Repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
verweist Nutzer inzwischen auf eine Vorschau eines gehosteten Foundry MCP Server. Befolge die alten experimentellen Startanweisungen nicht so, als beschrieben sie den aktuellen Dienst.
verweist Nutzer inzwischen auf eine Vorschau eines gehosteten Foundry MCP Server. Befolge die alten experimentellen Startanweisungen nicht so, als beschrieben sie den aktuellen Dienst.

Prüfe Protokollunterstützung und Produktionsreife für eine bestimmte Bereitstellung;
gehe nicht davon aus, dass eines der beiden Projekte gemessene Kundenergebnisse vorweisen kann.

## Praktische Projekte

Dies sind Erweiterungsaufgaben, keine zusätzlichen fertigen oder getesteten Beispiele.
Beginne lokal mit synthetischen Fixtures und simulierten Anbietern.

### Projekt 1: Multi-Provider-Routing erstellen

**Ziel:** Eine MCP-Schnittstelle beibehalten und drei Modelladapter vergleichen.

Eine hostseitige Routingrichtlinie mit expliziten Anbieter- und Modell-IDs implementieren.
Mit drei deterministischen lokalen Stubs beginnen und anschließend nicht verfügbare Anbieter,
Zeitüberschreitungen und unterschiedliche Antwortformate testen. Anmeldedaten der Anbieter außerhalb von
Prompts und der Versionsverwaltung halten. Einen mandantenbezogenen Cache erst hinzufügen, nachdem seine
Invalidierungsregeln festgelegt wurden. Routingentscheidungen, Latenz und Fehler melden, ohne
sensible Anfragetexte zu protokollieren.

**Abnahmenachweise:** Dieselbe Testsammlung mit jedem Adapter ausführen und zeigen,
welcher Anbieter jede Anfrage bearbeitet hat, die Weitergabe von Zeitüberschreitungen testen und nachweisen,
dass ein Cache-Eintrag keine Mandanten- oder Autorisierungsgrenzen überschreiten kann. Ein Dashboard
ist nur dann nützlich, wenn es diese Messwerte statt erfundener Einsparungen widerspiegelt.

### Projekt 2: Genehmigte Prompt-Versionen verwalten

**Ziel:** Prompts über eine einheitliche API versionieren, prüfen und abrufen.

Das Support-Szenario mit einem versionierten Prompt-Speicher erweitern. Entwürfe und
genehmigte Versionen trennen, die Genehmigung im Anwendungscode erzwingen und Lese-
und Änderungszugriffe unabhängig autorisieren. Die Prompt-Version in die Evaluierungsdatensätze aufnehmen.
Bei modernem MCP den Tool-Katalog nicht von vorherigen
Anfragen einer Verbindung abhängig machen; den Zugriff auf geschützte Daten zur Ausführungszeit erzwingen.

**Abnahmenachweise:** Zeigen, dass eine nicht autorisierte Änderung fehlschlägt, eine nicht genehmigte
Version nicht als genehmigt bereitgestellt werden kann und eine Evaluierung anhand einer angegebenen Version
reproduziert werden kann. Nur einen lokalen Testspeicher verwenden.

### Projekt 3: Inhalte mit Prüfung generieren

**Ziel:** Einen Generierungsablauf mit Prüfung, Feedback und Herkunftsnachweisen erstellen.

Das Support-Tool und den Prompt verwenden, um Kontext für einen lokalen Modell-Stub aufzubereiten.
Abgerufene Inhalte von vertrauenswürdigen Anweisungen getrennt halten. Quellrevision,
Modellkonfiguration und Prüferentscheidung zusammen mit jedem Entwurf speichern.
Die Veröffentlichung als separaten, ausdrücklich autorisierten Vorgang gestalten; für diese Übung keine echten
E-Mail-, Ticket- oder Social-Media-Schreibvorgänge hinzufügen.

**Abnahmenachweise:** Die Generierung von Entwürfen, abgelehnte und genehmigte
Prüfpfade sowie eine Eingabe mit irreführenden eingebetteten Anweisungen demonstrieren.
Die sachliche Übereinstimmung mit den festgelegten Artikeln messen, nicht nur die sprachliche Flüssigkeit der Ausgabe.

## Zukünftige Entwicklungen und Forschung

Diese Punkte als zu untersuchende Fragen betrachten, nicht als implementierte Protokollgarantien:

- Wie sollten Autorisierung und Aktualität des Caches organisationsübergreifend zusammenwirken?
- Welche multimodalen Arbeitsabläufe profitieren von MCP-Ressourcen statt von Tool-Eingaben?
- Wie kann ein Host Schema-, Berechtigungs- und Versionsänderungen vergleichen, bevor er
  einen aktualisierten Server aktiviert?
- Welche Nachweise sollte eine Registry zusätzlich zur Beschreibung eines Herausgebers verlangen?
- Wie sollte eine Edge-Bereitstellung Ressourcenbeschränkungen gegen Antwortlatenz abwägen?

Vorschläge mit der
[aktuellen Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
und [Erweiterungen](https://modelcontextprotocol.io/extensions/overview).
Beschreiben Sie einen vorgeschlagenen Compliance-Zusatz oder Zertifizierungsprozess nicht als
bereits vorhandene Funktion.

## Überprüfen Sie Ihr Verständnis

1. Welches Feld in der Client-Ausgabe zeigt, dass der Gesundheitsfall
   synthetisch ist? Warum belegt dieses Ergebnis keine klinische Wirksamkeit?
2. Überprüfen Sie, ob `finance.expected_loss_usd` lautet `"12.00"`. Berechnen Sie
   1,000 × 0.02 × (1 − 0.40) und vergleichen Sie den Wert mit dem Ergebnis.
3. Was muss die Anwendung zusätzlich tun, bevor sie eine Antwort veröffentlicht,
   wenn ein Prompt eine menschliche Genehmigung verlangt?

**Prüfung:** Das Feld des Gesundheitsobjekts `synthetic` lautet `true`; eine fiktive
Testvorrichtung ist keine klinische Studie. Die Berechnung ergibt 12 USD. Die Anwendung
muss Prüfung und Autorisierung selbst erzwingen: Prompt-Text allein verhindert
keinen Schreibvorgang.

## Weitere Übungen

1. Die Anwendungsrichtlinie eines Szenarios ändern, während die MCP-Schnittstelle unverändert bleibt.
   Feststellen, welche Tests geändert werden sollten und welche unverändert bleiben sollten.
2. Eine technische Spezifikation für ein praktisches Projekt verfassen, einschließlich Daten-
   grenzen, Fehlerverhalten und ausführbarer Abnahmekriterien.
3. Einen externen Server aus dem Begleitleitfaden auswählen. Die genaue Version,
   Host-Version, Transportart, Discovery-Antwort und das Ergebnis eines schreibgeschützten Tools dokumentieren.
   Nicht ausführbare Schritte dokumentieren und den Grund erläutern.
4. Ein Experiment in einer anderen Branche vorschlagen. Beispielhafte Ziele von
   gemessenen Ergebnissen trennen und angeben, wodurch die Hypothese widerlegt würde.

## Weitere Ressourcen

- [Offizielles Python-SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Lebenszyklus vom 28.07.2026](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorisierung vom 28.07.2026](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsofts MCP-Projektverzeichnis](https://github.com/microsoft/mcp)

## Zusammenfassung und nächste Schritte

Das Beispiel verwendet MCP, um synthetische Referenzen und deterministische
Berechnungen bereitzustellen. Die Anwendung ist weiterhin für Berechtigungen, Prüfungen und etwaige Modell-
aufrufe zuständig. Quellenbeschreibungen externer Server belegen weder Kompatibilität
noch Sicherheit.

Optional können Sie den [Microsoft-Serverleitfaden](microsoft-mcp-servers.md)erkunden oder
die geführte Lernreise mit [Modul 10: MCP-Arbeitsabläufe erstellen fortsetzen.](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->