# Testen und Debuggen

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.17.0**.
Das [Testverzeichnis](../../../../11-MCPServerHandsOnLabs/solution/tests) ist ausführbarer Quellcode, kein Pseudocode.
Planen Sie 45–90 Minuten ein, ohne die Einrichtung. Schließen Sie
[die Tool-Entwicklung](../06-Tools/README.md) und die
[Offline-Einrichtung](../solution/README.md#run-without-external-services).
Die Prüfungen mit der Live-Datenbank und dem Provider erfordern die optionalen Dienste aus den Labs 04
und 07; den Offline-Pfad können Sie auch ohne sie vollständig absolvieren.

## Lernziele

- Implementieren Sie Unit- und Integrationstestsuiten.
- Wählen Sie geeignete Grenzen für Tool-/und Datenbanktests.
- Debuggen Sie Protokoll-, Anwendungs-, Datenbank- und Providerfehler.
- Validieren Sie die Leistung unter realistischer Last.
- Überwachen Sie Ergebnisse mit aussagekräftiger Telemetrie.
- Automatisieren Sie deterministische Prüfungen in CI.

## Die Offline-Testsuite ausführen

Führen Sie im Verzeichnis `solution`nach der Installation von `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testdatei | Nachweis | Belegt nicht |
| --- | --- | --- |
| `test_protocol.py` | Echter offizieller Client/Server-Routing, alle Tools, deterministische Listenreihenfolge, MRTR, Validierung, verweigerte Stores, Abhängigkeitsfehler | Ausführung der Datenbankrichtlinie |
| `test_stdio.py` | Echter JSON-RPC-Subprozess-Transport, Discovery, `resultType`Versionsfehler, Fehler bei fehlender Ressource, MRTR, stderr-Protokollierung ohne Protokoll-Logbenachrichtigungen | HTTP-Autorisierung oder Host-Interoperabilität |
| `test_database.py` | Transaktionslokale Einstellungen, Parameterbindung, Rollback/Release-Vertrag | RLS-Durchsetzung durch PostgreSQL |
| `test_embeddings.py` | Echter HTTP-Client mit injiziertem Transport, Bereitstellungs-/Body-/und Audience-Vertrag, Providerfehler | Eine Live-Anfrage an Foundry |
| `test_documents.py` | Aktuelle Zielanweisungen, Python-/SQL-Syntax, JSON-Formen, Quelltextauszüge, lokale Links | Laufzeitverhalten der Cloud-/Konfiguration |
| `test_live_database.py` | Echte RLS mit eingeschränkter Rolle und Wiederverwendung des Pools, sofern konfiguriert | Cloud-HA oder Produktionsmaßstab |

Test-Fakes implementieren die externen Repository-/und Provider-Schnittstellen. Die Anwendung
enthält weder einen Mock-Modus noch ein Bypass-Flag. Der Wire-Harness verwendet eine nur für Tests vorgesehene
Composition Root mit derselben Tool-Registrierung und dem echten SDK.

## Mehrere Roundtrips untersuchen

Der manuelle MRTR-Test untersucht das Zwischenergebnis `InputRequiredResult`und bestätigt
die Form des Methodenschemas; anschließend wiederholt er den Aufruf mit/einem weiteren Versuch `ElicitResult`Außerdem testet er eine Antwort mit verweigertem Store sowie die Ergebnisse „Decline“
und „Cancel“. Der JSON-RPC-Test/beobachtet denselben Ablauf über eine echte stdio-Pipe.
Der Testclient verwendet den aktuellen Modus und sendet ausdrücklich

Der Test validiert und übernimmt die Antwort und prüft die ausgewählte Protokollversion. `server/discover`,
Ein Regressionstest führt den Einstiegspunkt des Beispielclients über echtes SDK-Routing aus
und verlangt trotz des synthetischen Discovery-Caches im Fixed-Modus eine Discovery-Anfrage.
Er initialisiert keine veraltete Sitzung und leitet die Protokollunterstützung nicht allein aus einer Paket-
version ab.
ist ein Zwischenergebnis, kein erfolgreich abgeschlossener Bericht.
`input_required` ist ein Zwischenergebnis, kein erfolgreich abgeschlossener Bericht.

## PostgreSQL separat überprüfen

Stellen Sie eine dedizierte Datenbank bereit und initialisieren Sie sie wie in
[Lab 04](../04-Database/README.md)beschrieben. Setzen Sie `TEST_DATABASE_URL` auf den eingeschränkten
Runtime-Login und führen Sie dann Folgendes aus:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Der Test erstellt oder löscht niemals eine Datenbank. Superuser- oder
`BYPASSRLS` Anmeldedaten gelten nicht als gültiger Nachweis. Der Test verwendet einen Pool mit einer Verbindung, um die
Wiederverwendung des Kontexts zu testen, prüft bekannte Summen für Seattle und/Redmond, die Ablehnung ohne Kontext, erzwingt einen Rollback und versucht einen unzulässigen Schreibzugriff.
Ohne diese DSN überspringt pytest die Live-Prüfung. Der übrige Teil der Testsuite

belegt nicht, dass PostgreSQL RLS durchgesetzt hat. Verwenden Sie eine entbehrliche, initialisierte Datenbank, keine
Produktionsanmeldedaten.
Produktionsanmeldedaten.

## Anhand der Grenzen debuggen

Beginnen Sie mit `test_protocol.py` für das Geschäftsverhalten und anschließend mit `test_stdio.py` für die
Serialisierung und/Rahmung. Prüfen Sie bei Live-Fehlern die Datenbankverbindung mit dem
eingeschränkten Login, bevor Sie einen MCP-Host starten. Überprüfen Sie die Providerkonfiguration
unabhängig mithilfe zugelassener Tools und bereinigter Protokolle.

Verwenden Sie Haltepunkte in `operation`dem Repository-Transaktionscode und dem Provider-
Adapter. Protokollieren Sie Toolnamen, Ergebnis und Dauer, nicht Eingabewerte oder Zugriffstoken.
Lassen Sie stderr für den Betreiber sichtbar; fügen Sie niemals Diagnose- `print` Aufrufe zum
stdout des stdio-Servers hinzu.

Der Server protokolliert über das Python- `logging` Modul nach stderr. Die MCP-Protokollierung ist in 2026-07-28 veraltet, daher ruft das Beispiel den SDK-Helfer für
Logbenachrichtigungen nicht auf. Der Wire-Test prüft, dass eine Anfrage, die den
Metadatenschlüssel
übergibt, trotzdem keine `io.modelcontextprotocol/logLevel` Logbenachrichtigung erhält, dass die Protokollzeile für den Betreiber auf stderr erscheint und
`notifications/message`dass stdout ausschließlich gültiges JSON-RPC enthält. Der Test ruft die entfernte persistente
Log-Level-Methode nicht auf. Führen Sie die Testsuite mit Warnungen als Fehlern aus, um nachzuweisen, dass die Anwendung
keinen veralteten SDK-Helfer verwendet:
keinen veralteten SDK-Helfer verwendet:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Aussagekräftige Lasttests entwerfen

Die Latenz ist die Zeit, die eine Anfrage benötigt. Die p95-Latenz ist der Wert, unter
dem 95 % der beobachteten Anfrage-Latenzen liegen. Ein Continuous-Integration- (CI-)
Job führt Prüfungen bei Änderungen automatisch aus.

Verwenden Sie synthetische Daten und getrennte Lastidentitäten. Erhöhen Sie die Parallelität schrittweise und
halten Sie dabei einen festen Query-/Relevanz-Korpus ein. Messen Sie die Latenzwerte p50,/p95,/p99 sowie die Timeout-
Rate, Wartezeit im Pool, CPU-Auslastung der Datenbank,/I//O, Provider-Drosselung und storeübergreifende
Korrektheit. Berücksichtigen Sie Abbrüche, Provider-429-/und 5xx-Fehler, kalte Caches sowie eine langsame
Abfrage, während ein anderer Store aktiv ist.

Geben Sie Datensatzgröße, Poolgrenzen, Indexkonfiguration, Hardware-/und Service-Tier,
Anfragemix und beobachtete Dauer an. Eine kurze Schleife mit gemockten Tools ist ein Routing-
Mikrobenchmark, kein Ergebnis zur Produktionsleistung oder Mandantenisolation.

## CI-Vertrag

CI sollte CPython 3.13.17 verwenden, `solution/requirements-test.txt`mcp 2.3.0 installieren und
`python -m pytest -q` den Befehl `solution`ausführen. Bei einem Exit-Code ungleich null muss der Job fehlschlagen.
Für die standardmäßigen Prüfungen sind keine Live-Zugangsdaten erforderlich. Beschränken Sie Zugangsdaten für Integrationstests auf einen geschützten, optionalen Job; legen Sie sie nicht gegenüber nicht vertrauenswürdigem Code offen.
Für die standardmäßigen Prüfungen sind keine Live-Zugangsdaten erforderlich. Beschränken Sie Zugangsdaten für Integrationstests auf einen geschützten, optionalen Job; legen Sie sie nicht gegenüber nicht vertrauenswürdigem Code offen.

Container-Builds, Cloud-Bereitstellung und UI-Interaktionen sind separate Prüfungen
und keine Annahmen, die an einen erfolgreichen Unit-Test geknüpft sind.

## Üben Sie

Fügen Sie einer nur für Tests vorgesehenen Anfrage einen falschen Store hinzu und eine fehlerhafte Provider-
Antwort in den Mock-Transport. Prüfen Sie, ob jeder Fehler an der erwarteten Grenze auftritt.
Entfernen Sie dann die Änderungen und führen Sie die Tests erneut aus. Notieren Sie, welche Nachweise erforderlich wären,
um jede externe Abhängigkeit in einer realen Umgebung zu überprüfen.

Prüfen Sie Ihr Verständnis: Ein erfolgreiches `test_database.py` Ergebnis belegt den gemockten
Transaktionsvertrag, nicht die tatsächliche RLS-Durchsetzung. Der konfigurierte Live-Datenbank-
test ist erforderlich, um die Richtlinie selbst zu überprüfen.

## Das haben Sie gelernt

Tests belegen Eigenschaften nur an den Grenzen, die sie tatsächlich ausführen.
[Zurück: Semantische Suche](../07-Semantic-Search/README.md) |
[Weiter: VS Code-Integration](../09-VS-Code/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->