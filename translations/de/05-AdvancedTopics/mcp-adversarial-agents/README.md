# Adversariales Multi-Agenten-Schlussfolgern mit MCP

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17**, `mcp` **2.3.0**, und `openai` **3.44.0**, festgelegt in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte 60–120 Minuten**, ohne Einrichtung, Downloads,
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
ab und bereiten Sie die [lokale Testumgebung](../README.md#run-and-validate).
Hier bedeutet adversarial, dass die Agents bewusst Gegenargumente berücksichtigen;
es erteilt ihnen keine Erlaubnis, Schutzmaßnahmen für Tools zu umgehen.
Eine Baseline ist ein Vergleichsansatz, etwa die Beantwortung derselben Fragen
mit einem Agenten, anhand dessen Sie die Debatte bewerten.

## Lernziele

- Unabhängigen Agents entgegengesetzte Argumentationsrollen mit gemeinsamen MCP-Belegen zuweisen.
- Die Herkunft der Belege erhalten und dabei die Gespräche der einzelnen Agents getrennt halten.
- Einen begrenzten Bewertungsschritt hinzufügen, der Unsicherheit ausweist.
- Einigkeit in einer Debatte von Korrektheit unterscheiden und die Toolrichtlinien zentral durchsetzen.

## Das Beispiel erkunden

Die [Debattenfunktion](../../../../05-AdvancedTopics/samples/debate.py) verwendet das aktuelle Provider-SDK und einen
offiziellen MCP- `Client`. Sie ruft dieselben schreibgeschützten Belege über ab und sendet sie anschließend an zwei unabhängige Responses-Aufrufe:
`route_query`, und sendet sie anschließend an zwei unabhängige Responses-Aufrufe:

| Rolle | Anweisung |
| --- | --- |
| Dafür | Für die Behauptung argumentieren und dabei Quelle und Unsicherheit anführen |
| Dagegen | Mit denselben Belegen gegen die Behauptung argumentieren |
| Bewertungsinstanz | Beide Argumente mit den Belegen vergleichen; Einigkeit ist kein Beweis |

`asyncio.TaskGroup` begrenzt die beiden parallelen Argumentationsaufgaben und bricht den
Geschwistertask ab, falls einer fehlschlägt. Ein dritter, separater Provider-Aufruf bewertet die Ergebnisse.
Für jedes Argument gilt eine Ausgabebegrenzung von 400 Tokens, für die Bewertungsinstanz eine von 500 Tokens.
Es gibt weder ein rekursives Starten von Agents noch eine unbegrenzte Debattenschleife.

Die Belege stammen aus der expliziten synthetischen Testvorrichtung in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Sie wird nicht als
Live-Wetter oder als Ersatz bei einem Provider-Ausfall dargestellt. Für eine Live-Rechercheübung
ersetzen Sie sie bewusst durch den
[getesteten Suchserver](../web-search-mcp/README.md), wobei URLs und Datumsangaben beibehalten werden.

## Ausführen und testen

Führen Sie von `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

aus den Test mit `debate` einem echten modernen MCP-Client und einem simulierten Provider aus. Er prüft die gemeinsamen Belege, die entgegengesetzten Rollen, getrennte Aufrufe,
die Eingabe der Bewertungsinstanz, Ausgabebegrenzungen und Fehlerbehandlung. Die
Eingabe der Bewertungsinstanz, Ausgabebegrenzungen und Fehlerbehandlung. Die
[Foundry-Bridge](../mcp-foundry-agent-integration/README.md) stellt das
Bereitstellungs- und Anmeldedatenmuster für eine Live-Hostanwendung bereit.

Um die Debatte von diesem Host aus aufzurufen, übergeben Sie dessen konfigurierten Provider-Client,
`Client(..., mode="2026-07-28")`, Bereitstellungsnamen und eine begrenzte Behauptung.
Bewahren Sie Provider-Anmeldedaten außerhalb von Prompts und Tool-Argumenten auf.
Die lokalen Tests prüfen keine Live-Modell-Debatten und belegen keine
Qualitätsverbesserungen oder das Verhalten der Cloud-Abrechnung. Zur Bewertung sind Anmeldedaten
und ein Evaluierungsdatensatz erforderlich.

## Grenzen und Sicherheit

Zwei Agents können dieselbe falsche Prämisse teilen. Eine Bewertungsinstanz kann flüssige Formulierungen
höher gewichten als Belege. Bewerten Sie das Muster anhand einer Einzelagenten-Baseline mit
Fragen mit bekannten Antworten, Zitatprüfungen und menschlicher Überprüfung. Messen Sie zusätzlich
Latenz und Kosten sowie die Fehlerrate.

Der Toolzugriff bleibt eine Entscheidung der Host-/Serverrichtlinie. Entgegengesetzte Rollen erteilen keine
Erlaubnis, Code auszuführen, private Ressourcen zu durchsuchen oder Genehmigungen zu umgehen.
Dieses Beispiel stellt absichtlich kein beliebiges Tool zur Codeausführung bereit.
Abgerufener Text bleibt nicht vertrauenswürdige Daten, auch wenn beide Agents ihn zitieren.

MCP hat keine Protokollsitzung, die den Agentenverlauf implizit gemeinsam nutzt. Diese
Funktion sendet ein explizites Belegpaket an separate Provider-Aufrufe.
Wenn Sie Debattenartefakte speichern, binden Sie Handles an die authentifizierte Identität,
begrenzen Sie die Aufbewahrungsdauer und autorisieren Sie Lesezugriffe erneut.

## Übung

Erstellen Sie einen kleinen Evaluierungssatz mit mehrdeutigen und falschen Behauptungen. Vergleichen Sie
Ergebnisse von Einzelagent, Debatte und menschlicher Überprüfung. Fügen Sie einen Fall mit
ausgefallenem Provider hinzu und bestätigen Sie, dass die Anwendung einen Fehler meldet, statt ein
Argument zu erfinden oder einen Konsens zu erklären.

## Überprüfen und zusammenfassen

Wenn beide Agents zustimmen, ist die Behauptung dann bewiesen? Nein. Sie können eine falsche Prämisse
oder irreführende Belege teilen. Prüfen Sie Quellen unabhängig und vergleichen Sie die Debatte
mit einer Baseline; der Host setzt weiterhin dieselben Toolberechtigungen durch.

## Wie geht es weiter

**Zurück:** [Protokollfunktionen](../mcp-protocol-features/README.md) ·
**Weiter:** kehren Sie zum [Index der fortgeschrittenen Themen](../README.md) zurück, um ein anderes Thema auszuwählen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->