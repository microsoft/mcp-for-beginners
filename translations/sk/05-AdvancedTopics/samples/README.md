# Spustiteľné pokročilé príklady MCP

Tieto ukážky sú určené pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, a
`azure-ai-ml` **1.35.2**, s úplnými pripnutými verziami v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testy používajú `pytest` **9.2.0**.
Požiadavky s viacerými kolami (MRTR) umožňujú serveru vyžiadať si vstup ešte predtým, ako klient
zopakuje operáciu s odpoveďou.

Riaďte sa [pokynmi na nastavenie modulu](../README.md#run-and-validate) na vytvorenie a aktiváciu
virtuálneho prostredia. Z `05-AdvancedTopics`spustite:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Zdrojový súbor | Lekcia | Externá služba |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) a [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Spracovanie kontextu, smerovanie, médiá, priebeh, zdroje, výzvy, MRTR | Žiadna; verejné syntetické testovacie dáta |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Bezstavové Streamable HTTP, kontroly hlavičiek Host/Origin | Žiadna; iba aritmetika, lokálne a bez overenia |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptér streamu s obmedzenou kapacitou a čistenie | Žiadna; fronty SDK v rámci procesu |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Priama náhrada poskytovateľa za Sampling | Nakonfigurované nasadenie modelu Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Skontrolovaná úloha Azure ML a nástroj registrovaného modelu | Nakonfigurovaný pracovný priestor, úloha a model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dvaja protichodní agenti a rozhodca nad spoločnými dôkazmi MCP | Vložený klient poskytovateľa |
| [Vyhľadávací server](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Štyri nástroje SerpAPI | Kľúč SerpAPI na živé vykonávanie |
| [Most Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Schválené volania funkcií agentov cez moderné MCP | Nakonfigurovaný projekt Foundry |

Testy simulujú platených/cloudových poskytovateľov na ich hranici, nikdy ako produkčný
záložný mechanizmus. Lokálne testy netestujú živé Azure/Foundry, SerpAPI ani
distribuované sprostredkovatele; tie vyžadujú pripravené zdroje a prihlasovacie údaje. Žiadny
úspešný lokálny test nepotvrdzuje oprávnenie ani kapacitu cloudu.

Väzba identity kontextového servera je používateľ operačného systému, ktorý ho spustil, a je vhodná
iba pre lokálne stdio. Nevystavujte ho ako zdieľanú službu HTTP. Použite
[príklad OAuth](../mcp-oauth2-demo/README.md) a
[bezpečnostné pokyny](../mcp-security/README.md) pre chránené vzdialené zdroje.

Základné API SDK nájdete v
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[volaní funkcií Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
a [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Vráťte sa na [index modulu](../README.md) a vyberte si lekciu a jej cvičenie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->