# Spustiteľné pokročilé príklady MCP

Tieto ukážky sú určené pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, a
`azure-ai-ml` **1.35.2**, s úplnými verziami uvedenými v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testy používajú `pytest` **9.2.0**.
Požiadavky s viacerými kolami (MRTR) umožňujú serveru vyžiadať si vstup ešte predtým, ako klient
zopakuje operáciu s odpoveďou.

Postupujte podľa pokynov na [nastavenie modulu](../README.md#run-and-validate) a vytvorte a aktivujte
virtuálne prostredie. V `05-AdvancedTopics`, spustite:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Zdroj | Lekcia | Externá služba |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) a [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Spracovanie kontextu, smerovanie, médiá, priebeh, zdroje, výzvy, MRTR | Žiadne; verejné syntetické testovacie údaje |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Bezstavové Streamable HTTP, kontrola Host/kontrola Origin | Žiadne; iba aritmetika, lokálne a bez autentifikácie |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Obmedzený adaptér prúdu a upratovanie po sebe | Žiadne; fronty SDK v rámci procesu |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Priama náhrada poskytovateľa pre Sampling | Nasadenie modelu Foundry podľa konfigurácie |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Skontrolovaná úloha Azure ML a nástroj registrovaného modelu | Pracovný priestor, úloha a model podľa konfigurácie |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dvaja protikladní agenti a rozhodca pracujúci so spoločnými dôkazmi MCP | Klient poskytovateľa vložený do systému |
| [Vyhľadávací server](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Štyri nástroje SerpAPI | Kľúč SerpAPI na živé spustenie |
| [Most Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Schválené volania funkcií agenta cez moderné MCP | Projekt Foundry podľa konfigurácie |

Testy simulujú platených/cloudových poskytovateľov na ich hranici, nikdy nie ako produkčné
záložné riešenie. Lokálne testy netestujú živé Azure/Foundry, SerpAPI ani
distribuované sprostredkovateľské služby; tie vyžadujú pripravené zdroje a prihlasovacie údaje. Žiadny
úspešný lokálny test neznamená oprávnenie na používanie cloudu ani potvrdenie jeho kapacity.

Väzba identity kontextového servera používa konto používateľa operačného systému, ktorý ho spustil, a je vhodná
iba pre lokálne stdio. Nevystavujte ho ako zdieľanú službu HTTP. Použite
[príklad OAuth](../mcp-oauth2-demo/README.md) a
[bezpečnostné pokyny](../mcp-security/README.md) pre chránené vzdialené zdroje.

Informácie o základných rozhraniach API SDK nájdete v dokumentácii
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[volania funkcií Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
a [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Vráťte sa na [index modulu](../README.md) a vyberte si lekciu a jej cvičenie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->