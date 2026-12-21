# Spustitelné pokročilé příklady MCP

Tyto ukázky jsou určeny pro [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, a
`azure-ai-ml` **1.35.2**, s úplnými připnutými verzemi v souboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testy používají `pytest` **9.2.0**.
Požadavky s více koly (MRTR) umožňují serveru vyžádat si vstup předtím, než klient
operaci zopakuje s odpovědí.

Postupujte podle [nastavení modulu](../README.md#run-and-validate) pro vytvoření a aktivaci
virtuálního prostředí. Z `05-AdvancedTopics`, spusťte:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Zdroj | Lekce | Externí služba |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) a [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | obslužné objekty kontextu, směrování, média, průběh, prostředky, výzvy, MRTR | Žádná; veřejná syntetická testovací data |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Bezstavové Streamable HTTP, Host/kontroly Origin | Žádná; pouze aritmetika, lokální a bez ověřování |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptér omezeného proudu a čištění | Žádné; fronty SDK v rámci procesu |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Přímá náhrada poskytovatele pro Sampling | Nakonfigurované nasazení modelu Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Prověřená úloha Azure ML a nástroj pro registrovaný model | Nakonfigurovaný pracovní prostor, úloha a model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dva soupeřící agenti a rozhodčí nad sdílenými důkazy MCP | Vložený klient poskytovatele |
| [Vyhledávací server](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Čtyři nástroje SerpAPI | Klíč SerpAPI pro živé spuštění |
| [Propojovací můstek Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Schválená volání funkcí agentů prostřednictvím moderního MCP | Nakonfigurovaný projekt Foundry |

Testy simulují placené/cloudové poskytovatele na jejich hranici, nikdy jako produkční
záložní řešení. Lokální testy neověřují živé Azure/Foundry, SerpAPI ani
distribuované zprostředkovatele; ty vyžadují připravené prostředky a přihlašovací údaje. Žádný
úspěšný lokální test nedokládá oprávnění ke cloudu ani jeho kapacitu.

Vazba identity serveru kontextu je uživatel operačního systému, který jej spouští, a je vhodná
pouze pro místní stdio. Nevystavujte jej jako sdílenou službu HTTP. Použijte
[příklad OAuth](../mcp-oauth2-demo/README.md) a
[bezpečnostní pokyny](../mcp-security/README.md) pro chráněné vzdálené prostředky.

Informace o základních rozhraních API SDK najdete v dokumentaci
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[volání funkcí Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
a [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Vraťte se na [rejstřík modulů](../README.md) a vyberte lekci a její cvičení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->