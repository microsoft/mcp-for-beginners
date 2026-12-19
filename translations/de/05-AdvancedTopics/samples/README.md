# Ausführbare erweiterte MCP-Beispiele

Diese Beispiele richten sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, und
`azure-ai-ml` **1.35.2**, mit den vollständigen Versionsfixierungen in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Tests verwenden `pytest` **9.2.0**.
Anfragen mit mehreren Roundtrips (MRTR) ermöglichen es einem Server, Eingaben anzufordern, bevor ein Client
einen Vorgang mit der Antwort erneut versucht.

Folgen Sie der [Moduleinrichtung](../README.md#run-and-validate) zum Erstellen und Aktivieren
einer virtuellen Umgebung. Führen Sie im Verzeichnis `05-AdvancedTopics`Folgendes aus:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Quelle | Lektion | Externer Dienst |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) und [Client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Kontext-Handles, Routing, Medien, Fortschritt, Ressourcen, Prompts, MRTR | Keine; öffentliche synthetische Testdaten |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Zustandsloses Streamable HTTP, Host/Origin-Prüfungen | Keine; nur Arithmetik, lokal und ohne Authentifizierung |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Begrenzter Stream-Adapter und Bereinigung | Keine; In-Process-SDK-Warteschlangen |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direkter Ersatz des Providers für Sampling | Konfigurierte Foundry-Modellbereitstellung |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Geprüfter Azure-ML-Auftrag und Tool für registrierte Modelle | Konfigurierter Workspace, Auftrag und Modell |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Zwei gegnerische Agenten und ein Richter mit gemeinsam genutzten MCP-Belegen | Eingesetzter Provider-Client |
| [Suchserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Vier SerpAPI-Tools | SerpAPI-Schlüssel für die Live-Ausführung |
| [Foundry-Bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Genehmigte Agenten-Funktionsaufrufe über modernes MCP | Konfiguriertes Foundry-Projekt |

Tests simulieren kostenpflichtige/Cloud-Anbieter an ihrer Schnittstelle, niemals als produktiven
Fallback. Die lokalen Tests testen weder Azure/Foundry noch SerpAPI oder
verteilte Broker; dafür sind bereitgestellte Ressourcen und Zugangsdaten erforderlich. Kein
erfolgreicher lokaler Test ist eine Aussage über Cloud-Autorisierung oder -Kapazität.

Die Identitätszuordnung des Kontextservers entspricht dem Benutzer des startenden Betriebssystems und eignet sich
nur für lokales stdio. Stellen Sie ihn nicht als gemeinsamen HTTP-Dienst bereit. Verwenden Sie das
[OAuth-Beispiel](../mcp-oauth2-demo/README.md) und
[Sicherheitshinweise](../mcp-security/README.md) für geschützte Remote-Ressourcen.

Informationen zu den zugrunde liegenden SDK-APIs finden Sie unter
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-Funktionsaufrufe](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
und [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Zurück zum [Modulindex](../README.md) um eine Lektion und ihre Übung auszuwählen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->