# Paleidžiami pažangūs MCP pavyzdžiai

Šie pavyzdžiai skirti [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ir
`azure-ai-ml` **1.35.2**, su visais tiksliais priklausomybių versijų fiksavimais faile
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testuose naudojama `pytest` **9.2.0**.
Kelių užklausų ir atsakymų ciklų užklausos (MRTR) leidžia serveriui paprašyti įvesties, prieš klientui
pakartojant operaciją su atsakymu.

Vadovaukitės [modulio sąrankos instrukcijomis](../README.md#run-and-validate) kad sukurtumėte ir aktyvintumėte
virtualiąją aplinką. Iš `05-AdvancedTopics`, paleiskite:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Šaltinis | Pamoka | Išorinė paslauga |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ir [klientas](../../../../05-AdvancedTopics/samples/advanced_client.py) | Konteksto apdorojimo priemonės, maršrutizavimas, medija, eiga, ištekliai, raginimai, MRTR | Nėra; vieši sintetiniai testiniai duomenys |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Būsenos neišsaugantis Streamable HTTP, Host/Origin patikros | Nėra; tik aritmetika, veikia lokaliai ir nereikalauja autentifikavimo |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Srauto adapteris su ribotu buferiu ir išteklių atlaisvinimu | Nėra; SDK eilės tame pačiame procese |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Tiesioginis Sampling teikėjo pakaitalas | Konfigūruotas Foundry modelio diegimas |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Peržiūrėta Azure ML užduotis ir registruoto modelio įrankis | Konfigūruota darbo sritis, užduotis ir modelis |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Du priešingų pozicijų agentai ir teisėjas, naudojantys bendrus MCP įrodymus | Įterptas teikėjo klientas |
| [Paieškos serveris](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Keturi SerpAPI įrankiai | SerpAPI raktas veikimui realiuoju laiku |
| [Foundry tiltas](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Patvirtinti agento funkcijų iškvietimai per šiuolaikinį MCP | Konfigūruotas Foundry projektas |

Testai imituoja mokamus/debesijos paslaugų teikėjus ties jų sąsaja, niekada kaip gamybinį
atsarginį variantą. Vietiniai testai netikrina veikiančios Azure/Foundry, SerpAPI ar
paskirstytųjų tarpininkų; jiems reikia paruoštų išteklių ir prisijungimo duomenų. Joks
sėkmingai išlaikytas vietinis testas nereiškia, kad debesijos naudojimas autorizuotas ar kad pakanka pajėgumų.

Konteksto serverio tapatybė susiejama su jį paleidusiu OS naudotoju; tai tinka
tik vietiniam stdio. Nediekite jo kaip bendros HTTP paslaugos. Naudokite
[OAuth pavyzdį](../mcp-oauth2-demo/README.md) ir
[saugumo gaires](../mcp-security/README.md) apsaugotiems nuotoliniams ištekliams.

Apie pagrindines SDK API žr.
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry funkcijų iškvietimas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
ir [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Grįžkite į [modulio rodyklę](../README.md) ir pasirinkite pamoką bei jos užduotį.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->