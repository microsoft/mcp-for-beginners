# Ein Modell direkt aufrufen

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, und
`azure-identity` **1.27.1**, festgelegt in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads,
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
ab und bereiten Sie die [lokale Testumgebung](../README.md#run-and-validate).
Ein Modellanbieter stellt den Dienst bereit, der Modellantworten generiert.
Die Responses API ist die hier verwendete Anbieterschnittstelle, über die Generierungen angefordert werden.

## Lernziele

- Generierungsparameter für Extraktion, Erklärungen und Brainstorming auswählen.
- Eingabegröße, Ausgabegröße, Latenz und Kosten begrenzen.
- Direkt einen Anbieter integrieren, statt das veraltete MCP Sampling zu verwenden.
- Ziele der Reproduzierbarkeit von Garantien unterscheiden, die ein Modelldienst nicht geben kann.
- Menschliche Freigabe und Anmeldedaten des Anbieters außerhalb nicht vertrauenswürdiger Modelleingaben halten.

## Architektur

Der [Generierungsserver](../../../../05-AdvancedTopics/samples/generation_server.py) stellt ein `generate`
Tool über das offizielle MCP SDK bereit. Es ruft eine konfigurierte Microsoft Foundry
Modellbereitstellung über die OpenAI-kompatible Responses API auf. MCP überträgt
Toolaufruf und Ergebnis; es wählt das Modell weder aus noch führt es aus.

| Aufgabe | Reasoning-Aufwand | Maximale Ausgabetokenzahl |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Dies sind Anwendungsvoreinstellungen, keine MCP-Felder und keine allgemein unterstützten Modell
parameter. Dieses Beispiel verwendet den GPT-5-Reasoning-Aufwand über die Responses API;
wählen Sie eine Bereitstellung, die beides unterstützt. Ein höherer Aufwand kann Latenz und die Anzahl der
Reasoning-Token erhöhen. Das `max_output_tokens` Limit umfasst Reasoning und
sichtbare Ausgabe. Daher kann eine Antwort unvollständig sein, wenn das Budget zu klein ist.
Nicht unterstützte Parameter müssen sichtbar fehlschlagen. Versuchen Sie es nicht stillschweigend erneut mit einem anderen
Modell und entfernen Sie keine Steuerungsoptionen.

Der Reasoning-Aufwand steuert, wie intensiv das Modell Schlussfolgerungen zieht; er ist keine
Steuerung der Zufälligkeit und **garantiert keine deterministische Ausgabe**. Änderungen der Anbieterversion,
der Infrastruktur und nichtdeterministischer Vorgänge können Antworten verändern.
Fixieren Sie nach Möglichkeit eine Bereitstellungsversion, protokollieren Sie Evaluierungseingaben und Anbieter
kennungen und vergleichen Sie Qualitätsmetriken, statt eine bytegenaue
Reproduzierbarkeit zu versprechen.

## Mit Ihrer Bereitstellung ausführen

Der Aufruf des konfigurierten Modells kann Kosten verursachen. Verwenden Sie eine autorisierte Bereitstellung
und ein festgelegtes Budget.

Führen Sie `05-AdvancedTopics`ausgehend von aus, installieren Sie die festgelegten Abhängigkeiten, melden Sie sich mit
`az login`an und legen Sie den Endpunkt sowie **den tatsächlichen Namen Ihrer Bereitstellung**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Der Endpunkt muss HTTPS verwenden und enden mit `/openai/v1/`. `DefaultAzureCredential`
ruft ein Token für den Foundry-Dienst ab; weder ein API-Schlüssel noch ein Benutzerzugriffstoken wird
als Toolargument übergeben. Gewähren Sie nur die erforderliche Rolle zum Aufrufen des Modells.
Führen Sie diesen stdio-Prozess über einen MCP-Host aus oder konfigurieren Sie den Host so, dass er ihn startet.
Übermitteln Sie keine frei formulierten Prompts mit Anmeldedaten oder personenbezogenen Daten.

Der Server validiert die Eingabelänge und die Aufgaben-Enumeration, leitet eine explizite
Bereitstellung und eine begrenzte Voreinstellung weiter und weist unvollständige oder leere Anbieter
antworten zurück. Anbieterfehler führen zu MCP-Toolfehlern statt zu einer erfundenen
Antwort. Prüfen Sie die Fehler- und Wiederholungsrichtlinie, bevor Sie für einen kostenpflichtigen Vorgang
automatische Wiederholungen hinzufügen.

## Ohne Cloud-Zugriff testen

```powershell
python -m pytest tests\test_providers.py -q
```

Die Tests verwenden einen Mock-Anbieter und prüfen die tatsächlichen SDK-Anfrageparameter,
den Umgang mit unvollständigen Antworten und die Weitergabe von Fehlern. Sie testen keine Live-
Generierung mit Foundry, für die eine konfigurierte Bereitstellung und Anmeldedaten erforderlich sind.
Mock-Tests belegen weder regionale Verfügbarkeit noch Modellunterstützung oder die
Autorisierung in einer Live-Umgebung.

## Menschliche Kontrolle

Generierungseinstellungen sind keine Einwilligung, und ein Modellaufruf ist nicht kostenlos. Trennen Sie drei
Aspekte voneinander:

| Aspekt | Behandelt in |
| --- | --- |
| **Kosten**: Tokenzahl, Latenz, Parallelität und Anbieterkosten begrenzen | [Skalierung: Kostenlimits des Anbieters](../mcp-scaling/README.md) und die obigen Voreinstellungen |
| **Einwilligung**: vor dem Senden von Nachrichten, Ausgeben von Geld oder Ändern von Daten durch ein Tool freigeben | [Sicherheitspraxis: Eine Toolanfrage bewerten](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Fehlende Eingabe**: der Server benötigt einen nicht sensiblen Wert vom Benutzer | [3.18-Anfragen mit mehreren Roundtrips](../../03-GettingStarted/18-multi-round-trip/README.md) |

Verwenden Sie 3.18 nur, um fehlende Angaben einzuholen. Der Server antwortet
`resultType: "input_required"` mit einer Elicitation-Anfrage, und der Client
wiederholt den ursprünglichen Aufruf mit der Antwort des Benutzers. Diese Antwort ist eine Eingabe, keine
Freigabe zum Ausgeben von Geld und auch kein MCP Sampling: In dieser Lektion wird der Modell
anbieter direkt aufgerufen.
Verwenden Sie stderr oder OpenTelemetry für Betriebsprotokolle. Wenn Sie die Protokollierung des Protokolls
beibehalten, beachten Sie den vom Aufrufer pro Anfrage festgelegten
`io.modelcontextprotocol/logLevel` und erstellen Sie ohne diese Vorgabe kein Protokoll-Log.

## Übung

Fügen Sie eine getestete Voreinstellung für Zusammenfassungen mit einem kleineren Ausgabebudget hinzu. Bewerten Sie sie
anhand derselben Eingaben wie `explain`, messen Sie Latenz und Antwortqualität und
protokollieren Sie die Bereitstellungsversion. Erklären Sie, warum eine Änderung des Reasoning-Aufwands keine
Garantie für Korrektheit oder Determinismus ist.

## Hinweis zu älteren Funktionen

MCP Sampling ist veraltet in `2026-07-28`. Neue Implementierungen sollten
direkt Anbieter-APIs aufrufen. Bei der Wartung aus Gründen der Kompatibilität
verwenden Sampling-Anfragen MRTR statt nicht angeforderter `sampling/createMessage` Aufrufe. Fügen Sie dem Beispiel keine
Sampling-Fähigkeit hinzu.

## Prüfen und zusammenfassen

Garantiert die Einstellung des Reasoning-Aufwands auf `none` jedes Mal dieselbe Antwort?
Nein. Die Bereitstellung und der Anbieter können weiterhin unterschiedliche Ergebnisse liefern. MCP überträgt die
Toolanfrage; der konfigurierte Anbieter führt die Generierung aus und muss
seine eigenen Zugriffs- und Kostenkontrollen durchsetzen.

## Referenzen

- [Veraltete Funktionen](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [OpenAI-kompatibler Foundry-Endpunkt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Wie geht es weiter?

**Zurück:** [Routing](../mcp-routing/README.md) ·
**Weiter:** [Skalierung](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->