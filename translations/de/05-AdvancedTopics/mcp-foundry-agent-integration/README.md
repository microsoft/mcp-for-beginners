# Microsoft Foundry-Agents mit aktuellem MCP verbinden

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, und `openai` **3.44.0**, festgelegt in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Setup, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
und die [Entra-Lektion der Stufe 3](../mcp-security-entra/README.md)ab. Die
Tests im Offline-Modus benötigen kein Foundry-Projekt; die Live-Bridge hingegen schon.
Rollenbasierte Zugriffskontrolle (RBAC) erteilt Berechtigungen über zugewiesene Rollen.

## Lernziele

- Ermitteln Sie einen echten MCP-Server und stellen Sie seine Tools einem Foundry-Agent zur Verfügung.
- Konfigurieren Sie einen Projektendpunkt und eine vorhandene Modellbereitstellung.
- Leiten Sie Funktionsaufrufe des Agents über einen offiziellen, versionsgebundenen MCP-Client weiter.
- Fordern Sie eine Genehmigung an, bewahren Sie Quelldaten auf und machen Sie Toolfehler sichtbar.
- Bereinigen Sie Unterhaltungen und Agent-Versionen, die von der Anwendung erstellt wurden.

## Warum eine Bridge auf Hostseite verwenden?

Dieses Beispiel verwendet **Foundry-Funktionstools und den offiziellen MCP-Client**
zur Orchestrierung von Tools, zum Anfordern von Genehmigungen und zur Verarbeitung von Antworten. Es
setzt nicht voraus, dass ein gehosteter nativer MCP-Connector die Zielrevision unterstützt.

Die [Bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) erstellt ein `PromptAgentDefinition` mit
`FunctionTool` Schemas, die vom MCP-Server ermittelt wurden. Der lokale Host führt
genehmigte Funktionsaufrufe mit `Client(..., mode="2026-07-28")`aus und sendet anschließend
`function_call_output` Elemente über die Foundry Responses API zurück. Die
Positivliste enthält nur das schreibgeschützte `route_query` Tool.

Microsoft Foundry ist der Produktname; das Python-Paket bleibt
`azure-ai-projects`unverändert. Das installierte SDK verwendet `agents.create_version` und
`get_openai_client()`, nicht Threads/und Runs der älteren Persistent Agents API.
Jede Responses-Anfrage enthält eine `AgentReference` Versionsbindung an die erstellte
Version. Die Bridge verwendet weder den reinen Vorschau-Agent-Endpunkt noch
wechselt sie stillschweigend zur neuesten Version, die von einem anderen Prozess erstellt wurde.

## Bridge, Toolkit und Toolbox im Vergleich

Die Bridge in dieser Lektion ist ein Kursmuster und kein Microsoft-Produkt: Ihr Host-
Code stellt einem Foundry-Agent MCP-Tools als Funktionstools bereit und genehmigt jeden
Aufruf. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ist etwas anderes: ein verwalteter MCP-Endpunkt in einem Foundry-Projekt. Ein Toolbox-Tool, das als
gekennzeichnet ist, `require_approval=always` blockiert nicht `tools/call`, daher muss der Agent-Code
den Nutzer weiterhin zuerst fragen, wie es diese Bridge tut. Die Kompatibilität von Toolbox mit
MCP 2026-07-28 **wurde nicht getestet**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) ist die
VS-Code-Erweiterung. Vergleichen Sie alle drei unter
[Toolkit, Toolbox und Bridge im Vergleich](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Bridge ausführen

Das Erstellen eines Agents und das Aufrufen eines Modells können Kosten verursachen; verwenden Sie ein autorisiertes
Projekt mit Budget.

Führen Sie ausgehend von `05-AdvancedTopics`die Installation der versionsgebundenen Anforderungen durch, melden Sie sich mit
`az login`an und verwenden Sie den Endpunkt, der in **Ihrem** Foundry-Projekt angezeigt wird:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Weisen Sie Ihrer Identität die erforderlichen Projekt- und Modellberechtigungen zu. Die Verfügbarkeit von Modellen,
Tools und Regionen variiert; überprüfen Sie sie in Ihrem Projekt, statt sich
auf eine feste Regionsliste oder einen fest codierten Modellnamen zu verlassen.

Die Bridge startet [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) als lokalen
stdio-Unterprozess. Prüfen Sie für jedes angeforderte Tool die genauen Argumente
und geben Sie `yes` zur Genehmigung ein. Jede andere Eingabe verweigert den Vorgang. Der Agent
kann die Positivliste nicht erweitern. Die Schleife endet nach höchstens sechs Antworten.

Tool-Ergebnisse behalten ein `source` Feld zur Herkunftsangabe bei. Eine Quellenangabe ist
kein externer Beleg; bewahren Sie bei einer Websuche stattdessen URLs und Datumsangaben
auf und überprüfen Sie Aussagen unabhängig. Tool-Ausgaben sind keine vertrauenswürdigen Anweisungen.

## Notebooks

Verwenden Sie das [Python-Notebook](./mcp_support_python.ipynb) um dieselbe Bridge auszuführen.
Das [Offline-Notebook](./mcp_support_local.ipynb) behandelt Discovery, Tools,
Ressourcen, Prompts und MRTR ohne Azure-Anmeldedaten.

Das lokale Notebook vermittelt zunächst die Grenzen der Verbindung und der Tool-Orchestrierung,
bevor Sie Foundry aufrufen.

## Grenzen testen

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Die Tests instanziieren aktuelle Modelltypen des Foundry-SDK, simulieren den Cloud-Client
und verbinden einen echten modernen MCP-Client mit dem Server der Lektion. Sie decken
Genehmigung und Ablehnung, das Übermitteln von Ergebnissen, die Zurückweisung unbekannter Tools und die Bereinigung ab.
Das Programm löscht nur die Unterhaltung und Agent-Version, die es selbst erstellt hat.
Fehler bleiben sichtbar, einschließlich Fehlern bei der Bereinigung.

Die Offline-Tests decken weder die Live-Erstellung von Foundry-Agents noch Modellaufrufe,
Abrechnung oder Entra-Autorisierung ab; dafür sind konfigurierte Ressourcen und
Anmeldedaten erforderlich. Die Tests belegen außerdem nicht die Kompatibilität nativer gehosteter MCP-Adapter.
Ersetzen Sie die Bridge nicht
durch ein gehostetes MCP-Tool, bevor Sie dessen Discovery, Versionsaushandlung,
HTTP-Routing, [Anfragen mit mehreren Roundtrips](../mcp-protocol-features/README.md#mrtr)
(MRTR)und Autorisierungsverhalten überprüft haben. Bei einem MRTR kann ein Server Eingaben anfordern,
bevor der Client den Vorgang mit der Antwort erneut versucht.

## Bereitstellungssicherheit

Bei stdio rufen Sie Anmeldedaten des Anbieters aus der Umgebung oder einer verwalteten
Identität ab. Senden Sie das Foundry-Token niemals als MCP-Token. Eine entfernte MCP-Ressource
benötigt eigene, an die Zielgruppe gebundene Anmeldedaten, Metadaten für geschützte Ressourcen und
Autorisierungsprüfungen; siehe [Entra ID](../mcp-security-entra/README.md).
Verwenden Sie uneingeschränkte benutzerdefinierte Authorization-Header oder automatische Genehmigungen nicht als
Abkürzung.

## Übung

Ersetzen Sie das Tool aus der Positivlisten-Fixture durch eines der getesteten
[Such-Tools](../web-search-mcp/README.md). Bewahren Sie dessen Schema und Quell-
URLs auf, verlangen Sie eine Genehmigung und ergänzen Sie Tests für abgelehnte Aufrufe und Ratenbegrenzungsfehler.
Führen Sie die Cloud-Übung nur mit einem autorisierten Projekt und Budget aus.

## Überprüfen und zusammenfassen

Wird eine Tool-Anfrage des Modells automatisch ausgeführt? Nein. Die Bridge prüft
ihre Positivliste und bittet den Nutzer, genau diese Argumente zu genehmigen. Sie sendet ein
separates Ergebnis an Foundry zurück und bereinigt die erstellten Ressourcen.

## Referenzen

- [Funktionsaufrufe in Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry-Prompt-Agents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wie geht es weiter?

**Zurück:** [Echtzeit-Websuche](../mcp-realtimesearch/README.md) ·
**Weiter:** [Kontext-Engineering](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->