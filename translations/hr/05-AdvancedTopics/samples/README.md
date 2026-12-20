# Izvedivi napredni MCP primjeri

Ovi su primjeri namijenjeni za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, i
`azure-ai-ml` **1.35.2**, s potpuno fiksiranim verzijama u
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testovi upotrebljavaju `pytest` **9.2.0**.
Zahtjevi s više ciklusa slanja i odgovora (MRTR) omogućuju poslužitelju da zatraži unos prije nego što klijent
ponovno pokuša operaciju s odgovorom.

Slijedite [postavljanje modula](../README.md#run-and-validate) da biste izradili i aktivirali
virtualno okruženje. U `05-AdvancedTopics`pokrenite:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Izvor | Lekcija | Vanjska usluga |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) i [klijent](../../../../05-AdvancedTopics/samples/advanced_client.py) | Rukovatelji konteksta, usmjeravanje, mediji, napredak, resursi, predlošci upita, MRTR | Ništa; javni sintetički testni podaci |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP s prijenosom u toku bez stanja, provjere za Host/Origin | Ništa; samo aritmetika, lokalno i bez autentifikacije |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adapter za ograničeni tok i čišćenje | Ništa; redovi čekanja SDK-a unutar procesa |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Izravna zamjena davatelja usluge za Sampling | Konfigurirana implementacija modela Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Pregledani Azure ML posao i alat za registrirani model | Konfigurirani radni prostor, posao i model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dva suprotstavljena agenta i sudac koji se služe zajedničkim MCP dokazima | Umetnuti klijent davatelja usluge |
| [Poslužitelj za pretraživanje](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Četiri alata SerpAPI-ja | Ključ SerpAPI-ja za izvršavanje uživo |
| [Most Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Odobreni pozivi funkcija agenta putem modernog MCP-a | Konfigurirani projekt Foundry |

Testovi simuliraju plaćene/pružatelje usluga u oblaku na njihovoj granici, nikad kao produkcijski
rezervni način rada. Lokalni testovi ne provjeravaju Azure/Foundry uživo, SerpAPI ni
distribuirane posrednike; za njih su potrebni dodijeljeni resursi i vjerodajnice. Nijedan
uspješan lokalni test ne potvrđuje autorizaciju ni kapacitet u oblaku.

Povezivanje identiteta na poslužitelju konteksta temelji se na korisniku operacijskog sustava koji ga pokreće; prikladno je
samo za lokalni stdio. Nemojte ga izlagati kao zajedničku HTTP uslugu. Upotrijebite
[primjer OAuth-a](../mcp-oauth2-demo/README.md) i
[sigurnosne smjernice](../mcp-security/README.md) za zaštićene udaljene resurse.

Za osnovne API-je SDK-a pogledajte
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[pozivanje funkcija Foundryja](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
i [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Vratite se na [indeks modula](../README.md) da biste odabrali lekciju i njezinu vježbu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->