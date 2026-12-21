# MCP in KI-Dienste für Unternehmen integrieren

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, und
`azure-ai-ml` **1.35.2**, festgelegt in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
ab, bevor Sie zu dieser Lektion zurückkehren. Folgen Sie für die lokale Testumgebung der
[Moduleinrichtung](../README.md#run-and-validate).
Rollenbasierte Zugriffskontrolle (RBAC) gewährt Berechtigungen über zugewiesene Rollen.
Microsoft Foundry bietet Dienste zum Erstellen von KI-Anwendungen. Azure
Machine Learning (Azure ML) bietet Dienste zur Verwaltung von ML-Aufträgen und -Modellen.

## Lernziele

- Ein konfiguriertes Azure OpenAI/Foundry-Modell über ein MCP-Tool aufrufen.
- Einen Microsoft Foundry-Agenten über den offiziellen MCP-Client mit Tools verbinden.
- Eine vom Betreiber konfigurierte Azure ML-Pipeline übermitteln und Modellmetadaten bereitstellen.
- Cloud-Anmeldedaten und Ressourcenauswahl außerhalb modellgesteuerter Eingaben halten.

## Ein Beispiel auswählen

Diese Quelldateien verwenden aktuelle SDKs. Ihre Tests verwenden simulierte Anbieter und
offizielle MCP-Clients:

| Integration | Quelle | Abgrenzung |
| --- | --- | --- |
| Direkte Modellgenerierung | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Das MCP-Tool ruft eine konfigurierte Responses-API-Bereitstellung auf |
| Foundry-Agenten-Orchestrierung | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Der Host ordnet genehmigte Funktionsaufrufe modernem MCP zu |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Der lokale Server stellt einen geprüften Auftrag und eine genaue registrierte Modellversion bereit |

MCP überträgt Anfragen, Schemas und Ergebnisse. Modellinferenz, der
Gesprächszustand des Agenten und ML-Computing bleiben Dienste außerhalb des Protokolls.
Weder Discovery noch eine Tool-Annotation berechtigen zur Nutzung dieser Dienste.

## Direkte Modell- und Agenteneinrichtung

Folgen Sie [der direkten Anbietergenerierung](../mcp-sampling/README.md) für den
OpenAI-kompatiblen Endpunkt und der [Foundry-Integration](../mcp-foundry-agent-integration/README.md)
für den Projektendpunkt. Verwenden Sie den tatsächlichen Bereitstellungsnamen aus Ihrer Ressource,
nicht einen aus einer Anleitung kopierten Modellnamen. Endpunkttypen sind nicht austauschbar.

`DefaultAzureCredential` verwendet Ihre autorisierte Entwicklungsidentität oder die
verwaltete Identität einer Bereitstellung. Weisen Sie nur die Rollen zu, die der jeweilige Dienst benötigt.
Das Bearer-Token des Modelldienstes ist kein MCP-Zugriffstoken; leiten Sie es nicht
an eine andere Ressource weiter.

## Azure ML-Konfiguration

Das ML-Beispiel akzeptiert in seinen Tool-Argumenten weder ein beliebiges Abonnement noch ein beliebiges Modell, einen Dateisystempfad
oder einen ausführbaren Auftrag. Der Betreiber legt Folgendes fest:

| Variable | Wert |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Abonnement mit dem Workspace |
| `AZURE_RESOURCE_GROUP` | Ressourcengruppe des Workspaces |
| `AZURE_ML_WORKSPACE` | Vorhandener Workspace |
| `AZURE_ML_JOB_FILE` | Absoluter Pfad zum geprüften Auftrag/Pipeline-YAML |
| `AZURE_ML_MODEL_NAME` | Name des vorhandenen registrierten Modells |
| `AZURE_ML_MODEL_VERSION` | Genaue Version des registrierten Modells |

Aus `05-AdvancedTopics`, mit installierten festgelegten Anforderungen und einer
autorisierten Identität:

```powershell
python samples\ml_server.py
```

Konfigurieren Sie Ihren MCP-Host so, dass er diesen stdio-Befehl startet. `model_metadata` liest
die Identität und Version des konfigurierten Modells. `submit_pipeline` ruft
`MLClient.jobs.create_or_update` mit dem durch `load_job`geladenen Auftrag auf; das Tool
gibt Name, ID und Status der Übermittlung zurück, ohne zu behaupten, der Auftrag sei abgeschlossen.
Das geprüfte YAML muss auf autorisierte Compute-Ressourcen, Umgebungen und Eingaben verweisen.

**Das Übermitteln einer Pipeline ist ein Nebeneffekt und kann Kosten verursachen.** Verlangen Sie vor der Ausführung die Genehmigung des Hosts
und Azure RBAC. Die destruktiven/nicht idempotenten
Annotationen sind Hinweise, kein Durchsetzungsmechanismus. Stellen Sie diesen lokalen
Prozess nicht als nicht authentifizierten Remotedienst bereit und wiederholen Sie
eine Übermittlung mit ungewissem Status nicht automatisch. Die Bereitstellung eines neuen Online-Modellendpunkts ist ausdrücklich
eine Aufgabe für den Betreiber und kein in der Modellerkennung versteckter Nebeneffekt.

## Validierung und Übung

```powershell
python -m pytest tests\test_providers.py -q
```

Die Tests verwenden aktuelle SDK-Modelltypen und Simulationen für kostenpflichtige/Cloud-Vorgänge.
Sie prüfen weder die Live-Generierung mit Foundry noch die Agentenerstellung, die Übermittlung an Azure ML, den Modellzugriff oder die
Bereitstellung. Testen Sie diese Vorgänge mit Anmeldedaten und
bereitgestellten Ressourcen; simuliertes Verhalten ist kein Nachweis für Live-Berechtigungen oder Modellverfügbarkeit.
Verfügbarkeit.

Wählen Sie eine Integration aus und legen Sie die Grenzen für Identität, Einwilligung, Datenspeicherung und
Kosten fest. Testen Sie vor dem Live-Durchlauf einen Anbieterausfall und einen verweigerten Vorgang.
Bewahren Sie zurückgegebene Auftrags-IDs auf, damit ein Betreiber Arbeiten prüfen oder
abbrechen kann, ohne sie erneut zu übermitteln.

## Prüfen und zusammenfassen

Wenn `submit_pipeline` eine Auftrags-ID zurückgibt, ist das Training dann abgeschlossen? Nein. Die ID
bestätigt die Übermittlung, nicht den Abschluss; prüfen Sie den Auftragsstatus separat. Der
Host muss den Nebeneffekt genehmigen, und Cloud-Anmeldedaten bleiben getrennt von der
MCP-Autorisierung.

## Referenzen

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry-Funktionsaufrufe](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure-OpenAI-SDK-Unterstützung](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Wie geht es weiter?

**Zurück:** [Fallstudie zu Modul 09](../../09-CaseStudy/README.md) ·
**Weiter:** [Multimodale Inhalte](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->