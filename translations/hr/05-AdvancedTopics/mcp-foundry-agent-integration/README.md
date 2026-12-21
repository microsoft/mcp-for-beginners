# Povežite Microsoft Foundry agente s aktualnim MCP-om

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, i `openai` **3.44.0**, prikvačene u
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje 60–120 minuta**, bez postavljanja, preuzimanja,
i dodjele resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i [lekciju Entra iz 3. faze](../mcp-security-entra/README.md).
Izvanmrežni testovi ne zahtijevaju projekt Foundry; most uživo zahtijeva.
Kontrola pristupa na temelju uloga (RBAC) dodjeljuje dopuštenja putem dodijeljenih uloga.

## Ciljevi učenja

- Otkrijte stvarni MCP poslužitelj i omogućite njegove alate agentu Foundry.
- Konfigurirajte krajnju točku projekta i postojeću implementaciju modela.
- Usmjerite pozive agentovih funkcija putem službenog MCP klijenta s fiksnom verzijom.
- Zahtijevajte odobrenje, sačuvajte izvorne podatke i prikažite pogreške alata.
- Očistite razgovore i verzije agenata koje je aplikacija stvorila.

## Zašto koristiti most na strani domaćina

Ovaj primjer koristi **funkcijske alate Foundryja i službeni MCP klijent**
za orkestriranje alata, traženje odobrenja i obradu odgovora. Ne
pretpostavlja da izvorni MCP poveznik u oblaku podržava ciljanu reviziju.

Most [most](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) stvara `PromptAgentDefinition` s
`FunctionTool` shemama otkrivenima na MCP poslužitelju. Lokalni domaćin izvršava
odobrene pozive funkcija pomoću `Client(..., mode="2026-07-28")`, a zatim šalje
`function_call_output` stavke natrag putem API-ja Foundry Responses. Popis
dopuštenih sadrži samo alat `route_query` .

Microsoft Foundry naziv je proizvoda; paket za Python i dalje se zove
`azure-ai-projects`. Instalirani SDK upotrebljava `agents.create_version` i
`get_openai_client()`, a ne niti/pokretanja iz starijeg API-ja Persistent Agents.
Svaki zahtjev Responses sadrži `AgentReference` fiksnu verziju stvorene
. Most ne koristi krajnju točku agenta dostupnu samo u pretpregledu niti neprimjetno
prelazi na najnoviju verziju koju je stvorio neki drugi proces.

## Most, Toolkit ili Toolbox

Most iz ove lekcije obrazac je tečaja, a ne Microsoftov proizvod: kod vašeg domaćina
nudi MCP alate agentu Foundry kao funkcijske alate i odobrava svaki
poziv. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
nešto je drugo: upravljana MCP krajnja točka u projektu Foundry. Alat Toolbox
označen kao `require_approval=always` ne blokira `tools/call`, pa kod agenta
i dalje mora prvo pitati korisnika, kao što to čini ovaj most. Kompatibilnost alata Toolbox s
MCP-om 2026-07-28 **nije testirana**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) je
proširenje za VS Code. Usporedite sva tri u odjeljku
[Toolkit, Toolbox ili most](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Pokretanje mosta

Stvaranje agenta i pozivanje modela može uzrokovati troškove; upotrijebite ovlašteni
projekt s proračunom.

U direktoriju `05-AdvancedTopics`, instalirajte zahtjeve s fiksnim verzijama, prijavite se pomoću
`az login`, a krajnju točku preuzmite iz **svog** projekta Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Dodijelite svom identitetu potrebna dopuštenja za projekt i model. Dostupnost modela,
alata i regija varira; provjerite je u svom projektu umjesto
da se oslanjate na fiksni popis regija ili tvrdo kodirani naziv modela.

Most pokreće [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) kao lokalni
stdio potproces. Za svaki zatraženi alat pregledajte njegove točne argumente
i upišite `yes` za odobrenje. Svaki drugi unos odbija operaciju. Agent
ne može proširiti popis dopuštenih alata. Petlja se zaustavlja nakon najviše šest odgovora.

Rezultati alata čuvaju polje `source` radi praćenja podrijetla. Oznaka izvora nije
vanjski citat; pri upotrebi web-pretraživanja umjesto toga sačuvajte URL-ove i datume
te neovisno provjerite tvrdnje. Izlaz alata nije pouzdana uputa.

## Bilježnice

Upotrijebite [bilježnicu za Python](./mcp_support_python.ipynb) da biste pokrenuli isti most.
Ta [izvanmrežna bilježnica](./mcp_support_local.ipynb) obuhvaća vježbe otkrivanja, alata,
resursa, upita i MRTR-a.

Lokalna bilježnica podučava povezivanje i granicu orkestracije alata
prije pozivanja Foundryja.

## Testiranje granica

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testovi instanciraju aktualne vrste modela iz SDK-a Foundry, oponašaju klijent oblaka
i povezuju stvarni moderni MCP klijent s poslužiteljem lekcije. Obuhvaćaju
odobravanje i odbijanje, slanje rezultata, odbacivanje nepoznatih alata i čišćenje.
Program briše samo razgovor i verziju agenta koje je sam stvorio.
Pogreške ostaju vidljive, uključujući pogreške tijekom čišćenja.

Izvanmrežni testovi ne provjeravaju stvaranje agenata Foundry uživo, pozivanje modela,
naplatu ni autorizaciju Entra; za to su potrebni konfigurirani resursi i
vjerodajnice. Testovi također ne potvrđuju kompatibilnost izvornih adaptera MCP-a
u oblaku. Nemojte zamijeniti most
alatom MCP u oblaku dok ne provjerite njegovo otkrivanje, pregovaranje o verziji,
HTTP usmjeravanje, [zahtjeve s više povratnih putovanja](../mcp-protocol-features/README.md#mrtr)
(MRTR), ni ponašanje autorizacije. MRTR omogućuje poslužitelju da zatraži unos
prije nego što klijent ponovi operaciju s odgovorom.

## Sigurnost implementacije

Za stdio dohvatite vjerodajnice pružatelja iz okruženja ili upravljanog
identiteta. Nikad ne šaljite token Foundry kao MCP token. Udaljeni MCP resurs
treba vlastitu vjerodajnicu vezanu uz publiku, metapodatke zaštićenog resursa i
provjere autorizacije; pogledajte [Entra ID](../mcp-security-entra/README.md).
Nemojte koristiti neograničena prilagođena zaglavlja Authorization ni automatska odobrenja kao
prečac.

## Vježba

Zamijenite ogledni alat s popisa dopuštenih jednim od testiranih
[alata za pretraživanje](../web-search-mcp/README.md). Sačuvajte njegovu shemu i izvorne
URL-ove, zahtijevajte odobrenje i dodajte testove za odbijene pozive i pogreške zbog ograničenja
brzine. Pokrenite vježbu u oblaku samo s ovlaštenim projektom i proračunom.

## Provjera i sažetak

Pokreće li se alat automatski na zahtjev modela za njegov poziv? Ne. Most provjerava
popis dopuštenih alata i traži od korisnika da odobri točne argumente. Zaseban
rezultat šalje natrag Foundryju i čisti resurse koje je stvorio.

## Reference

- [Pozivanje funkcija u Foundryju](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenti upita u Foundryju](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Što slijedi

**Prethodno:** [web-pretraživanje u stvarnom vremenu](../mcp-realtimesearch/README.md) ·
**Sljedeće:** [inženjerstvo konteksta](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->