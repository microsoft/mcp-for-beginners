# Izvedljivi napredni primeri MCP

Ti primeri ciljajo na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabljajo Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, in
`azure-ai-ml` **1.35.2**, z vsemi različicami, natančno določenimi v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testi uporabljajo `pytest` **9.2.0**.
Zahteve z večkratnimi izmenjavami (MRTR) omogočajo strežniku, da zahteva vhodne podatke, preden odjemalec
ponovi operacijo z odgovorom.

Upoštevajte [nastavitev modula](../README.md#run-and-validate) za ustvarjanje in aktiviranje
navideznega okolja. V `05-AdvancedTopics`zaženite:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Vir | Lekcija | Zunanja storitev |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) in [odjemalec](../../../../05-AdvancedTopics/samples/advanced_client.py) | Kontekstni ročaji, usmerjanje, predstavnost, napredek, viri, pozivi, MRTR | Brez; javni sintetični testni podatki |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Brezstanjni Streamable HTTP, preverjanja Host/in Origin | Brez; samo aritmetika, lokalno in brez preverjanja pristnosti |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Omejeni pretočni adapter in čiščenje | Brez; čakalne vrste SDK v istem procesu |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Neposredna zamenjava ponudnika za Sampling | Konfigurirana namestitev modela Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Pregledano opravilo Azure ML in orodje za registrirani model | Konfiguriran delovni prostor, opravilo in model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dva nasprotujoča si agenta in razsodnik na podlagi skupnih dokazov MCP | Vstavljeni odjemalec ponudnika |
| [Iskalni strežnik](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Štiri orodja SerpAPI | Ključ SerpAPI za izvajanje v živo |
| [Most Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Odobreni klici funkcij agenta prek sodobnega MCP | Konfiguriran projekt Foundry |

Testi posnemajo plačljive/ponudnike oblačnih storitev na njihovi meji, nikoli pa kot produkcijsko
nadomestilo. Lokalni testi ne preizkušajo delujočih Azure/Foundry, SerpAPI ali
porazdeljenih posrednikov; ti zahtevajo zagotovljene vire in poverilnice. Noben
uspešno opravljen lokalni test ne potrjuje pooblastil ali zmogljivosti v oblaku.

Vezava identitete kontekstnega strežnika uporablja uporabnika operacijskega sistema, ki ga zažene, zato je primerna
samo za lokalni stdio. Ne izpostavljajte ga kot storitve HTTP v skupni rabi. Za zaščitene oddaljene vire uporabite
[primer OAuth](../mcp-oauth2-demo/README.md) in
[varnostna navodila](../mcp-security/README.md) za zaščitene oddaljene vire.

Za osnovne API-je SDK glejte
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[klicanje funkcij Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
in [Azure ML SDK.](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Vrnite se na [kazalo modulov](../README.md) in izberite lekcijo in njeno vajo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->