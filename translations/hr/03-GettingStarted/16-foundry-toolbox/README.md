# Što je Foundry Toolbox?

**Neobavezno – potrebni su resursi u oblaku.** Ova lekcija nije dio besplatnog početničkog programa.

**Razina:** Srednja; neobavezno. **Procjena trajanja:** 15 minuta za
praktične korake ako već imate toolbox, 30–45 minuta uključujući
čitanje. **Preduvjet:** [Stvaranje klijenta](../02-client/README.md),
[Pregled i otklanjanje pogrešaka na poslužitelju](../13-mcp-inspector/README.md)te
[Toolkit, Toolbox ili bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Neobavezni put:** Nakon [Pregleda i otklanjanja pogrešaka na poslužitelju](../13-mcp-inspector/README.md);
vratite se na [put učenja](../README.md#your-learning-path).

> [!WARNING]
> **Potrebni su Azureovi (resursi koji se naplaćuju).** Potrebna vam je pretplata na Azure, projekt
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> s toolboxom i implementiranim modelom. Ti resursi mogu stvarati troškove
> dok postoje. Preskočite ovu lekciju ako pratite besplatni početnički
> program; nijedan kasniji dio tečaja ne ovisi o njoj.

<!-- Separate callouts. -->

> Ova je lekcija namijenjena za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Napomena o hostiranoj krajnjoj točki:** To se odnosi na lokalni kod i alate ovog tečaja,
a ne na Microsoftovu hostiranu uslugu. Ova lekcija ne potvrđuje koju reviziju MCP-a
koristi hostirana krajnja točka Foundry Toolboxa, a tečaj nije
testirao tu krajnju točku u odnosu na `2026-07-28`. Prije nego što se oslonite na bilo kakvo `2026-07-28`
ponašanje, provjerite
[dokumentaciju za Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
i verziju protokola koju vaš klijent stvarno dogovori; skripta iz
[3. koraka](#step-3-list-tools-with-python) ispisuje je. Pratite napredak u
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čišćenje nakon završetka

Ova lekcija samo čita podatke iz toolboxa, pa ne stvara resurse. Ako ste
stvorili toolbox ili projekt samo za ovu lekciju, izbrišite ga nakon toga kako biste
prestali plaćati za njega:

1. Uklonite pristupni token iz ljuske (pogledajte [1. korak](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` u PowerShellu ili `unset TOKEN` u bashu.
2. Izbrišite toolbox pomoću
   [Azure Developer CLI-ja](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` verzije 1.25 ili novije s `microsoft.foundry` proširenjem), ili ga izbrišite
   na kartici Toolboxes u Foundry Toolkitu:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Nakon brisanja toolboxa njegova krajnja točka prestaje raditi.
3. Ako ste stvorili grupu resursa samo za ovu lekciju, izbrišite je
   na portalu Azure ili pokrenite `azd down` iz mape projekta koja ju je
   stvorila. `azd down` trajno briše sve u toj grupi
   resursa, stoga ga nemojte pokretati za zajednički ili postojeći projekt. Pogledajte
   [Čišćenje resursa](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Što ćete naučiti

Na kraju ove lekcije moći ćete:

- Objasniti što je Foundry toolbox i koje vrste alata može grupirati.
- Opisati kako se agenti povezuju s toolboxom.
- Prijaviti se pomoću Microsoft Entra ID-ja i navesti alate toolboxa pomoću MCP Inspectora
  i Python MCP klijenta.
- Objasniti zašto `require_approval=always` samo po sebi ne zaustavlja poziv alata.

## Toolkit, Toolbox i bridge različite su stvari

**Foundry Toolkit** je proširenje za VS Code. **Foundry Toolbox** je upravljana
MCP krajnja točka u projektu Foundry; upravo je to tema ove lekcije.
**MCP bridge** iz [lekcije 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
uzorak je tečaja u kojem vlastiti kod prosljeđuje MCP alate agentu. Pogledajte
i [usporednu tablicu](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) i
pojmovnik [pojmovnik](../../00-Introduction/glossary.md#foundry-toolbox).

## Što je toolbox?

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je odabrani skup alata koji Foundry izlaže putem **jedne krajnje točke kompatibilne s MCP-om
krajnje točke**. Stvorite ga jednom u projektu Foundry, a svaki agent ili MCP klijent
s pristupom može otkriti njegove alate i koristiti ih. Vjerodajnice za svaki alat pohranjene su
u projektnim vezama, a ne u kodu agenta.

Svaka promjena toolboxa stvara nepromjenjivu **verziju**. Prva verzija
postaje `default_version`; kasnije verzije moraju se promovirati prije nego što ih agenti
mogu vidjeti.

### Vrste alata koje toolbox može grupirati

Prema popisu [podržanih alata](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
jedan toolbox može kombinirati:

- [MCP poslužitelje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  uključujući [upravljane MCP poslužitelje koje pokreću prostori naziva konektora](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Pretpregled**)
- [OpenAPI alate](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agente međusobno (A2A) alate](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Pretraživanje weba](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpreter koda, pretraživanje datoteka, preglednik
  automatizaciju, Fabric IQ, Work IQ i alat za podsjetnike
- [Pretraživanje alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  koje dodaje `tool_search` i `call_tool` pomoćne alate za velike toolboxe
- [Vještine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Pretpregled**)

Neki agentovi alati ne mogu se smjestiti u toolbox, uključujući
[pozivanje funkcija](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nije svaka vrsta alata dostupna u svakoj regiji ili sa svakim modelom.

## Kako se toolbox povezuje s agentima

Toolbox je MCP poslužitelj kojem se pristupa putem Streamable HTTP-a. Pozivatelji šalju
nosivi token Microsoft Entra za opseg `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstualni opis:* agent ili MCP klijent šalje MCP zahtjeve s Entra
tokenom jednoj krajnjoj točki toolboxa. Toolbox prosljeđuje svaki poziv odgovarajućem
MCP poslužitelju, OpenAPI alatu, A2A agentu ili ugrađenom alatu, koristeći vjerodajnice
pohranjene u projektnim vezama.

Uobičajeni načini povezivanja:

- **Hostirani agenti** s integracijama koje održava Microsoft za
  [Python i .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (pogledajte [hostirane agente](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** s [Upotreba Foundry Toolboxa s LangChainom](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Bilo koji MCP klijent**, primjerice MCP Inspector ili Python klijent iz ove
  lekcije, za provjeru alata koje toolbox izlaže.

Toolbox ima dva [uzorka krajnjih točaka](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Uloga | Krajnja točka | Svrha |
| --- | --- | --- |
| Potrošač | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Povezivanje agenata; uvijek poslužuje `default_version` |
| Razvojni programer | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testiranje određene verzije prije njezine promocije |

`{project_endpoint}` izgleda ovako
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Odobravanje je odgovornost vašeg agenta

Toolbox može označiti alat `require_approval=always`. Krajnja točka **ne
blokira poziv** `tools/call` tom alatu: agent ga i dalje može pozvati, a da se nikoga ne
pita. Vlastiti kod agenta mora korisniku prikazati naziv alata i
argumente, pričekati potvrdu i tek tada izvršiti poziv. Sam upit sustava
to ne provodi. Pogledajte
[Provedba odobravanja alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
upute za odobravanje u [Dodavanje LLM-a klijentu](../03-llm-client/README.md),
i tipizirano`yes` odobravanje u
[lekciji 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Navođenjem alata ne pokreću se. Primjeri u ovoj lekciji samo navode alate.

## Prije početka

Potrebno vam je:

- Postojeći projekt Foundry koji već ima toolbox. Da biste ga stvorili, slijedite upute za
  [Stvaranje toolboxa i upravljanje njime](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ili [brzi početak rada s toolboxom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Uloga **Foundry User** u projektu
  ([preduvjeti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [prijavljen](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  u `az login` klijentu koji posjeduje projekt.
- Node.js 26.14.0 LTS za MCP Inspector i Python 3.13 za Python klijent.

### Dohvaćanje krajnje točke toolboxa

Upotrijebite **potrošačku** krajnju točku. Možete:

- U VS Codeu odabrati **Foundry Toolkit** na traci aktivnosti. U odjeljku
  **Moji resursi**, proširiti projekt, a zatim **Alati**. Na kartici **Toolboxes**
  kopirati vrijednost u stupcu **URL krajnje točke** .
- Ili pokrenuti `azd ai toolbox show <toolbox-name>` i sastaviti URL prema gornjem
  potrošačkom uzorku.

Pohranite ga u varijablu okruženja. U PowerShellu:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

U bashu:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1. korak: prijava i dohvaćanje tokena

Inspectoru je potreban nosivi token. Dohvatite kratkotrajni Entra token za Foundry i
pohranite ga u varijablu okruženja. Nikad ne stavljajte token u URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Čuvajte token kao lozinku. Nemojte ga ispisivati, dijeliti ni predavati u repozitorij.
> Tokeni uneseni u naredbeni redak mogu završiti u povijesti ljuske ili na popisima
> procesa, stoga uklonite varijablu kada završite (pogledajte
> [Čišćenje](#clean-up-when-you-finish)).

## 2. korak: navođenje alata pomoću MCP Inspectora

Pokrenite fiksiranu verziju Inspector CLI-ja za toolbox. Šalje `tools/list` i
ispisuje rezultat.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Svaki alat u rezultatu ima `name`, `description`, `inputSchema`, i
za alate toolboxa, `_meta.tool_configuration.require_approval` vrijednost. Inspector
redigira osjetljiva zaglavlja pri ispisu. Dodatne mogućnosti Inspectora potražite u odjeljku
Pogledajte [Pregled i otklanjanje pogrešaka na poslužitelju](../13-mcp-inspector/README.md).

## 3. korak: navođenje alata pomoću Pythona

Skripta [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) prijavljuje se pomoću
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
koji ponovno upotrebljava vašu `az login` sesiju. Povezuje se s toolboxom, navodi svaki
alat i ispisuje njegov naziv, postavku odobravanja i opis. Nikad
ne poziva alat ni ne ispisuje token.

Iz `16-foundry-toolbox/python` mape:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skripta čita `TOOLBOX_ENDPOINT` iz okruženja. Umjesto toga možete kopirati
`.env.example` u `.env` i zalijepiti krajnju točku; `.env` Git zanemaruje
. Ako varijabla nedostaje, skripta se zaustavlja prije prijave.

Osnovni dio skripte šalje token kao zaglavlje i traži popis alata:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` omogućuje klijentu da se vrati na starije rukovanje povezivanjem kada
je to poslužitelju potrebno. Skripta ispisuje verziju protokola koju je klijent stvarno
dogovorio, pa možete vidjeti koju je verziju upotrijebio toolbox.

Primjer izlaza (služi samo kao ilustracija; nazivi alata, verzija i opisi
bit će drukčiji):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Kad bi `send_email` agent upotrebljavao, kod agenta morao bi zatražiti potvrdu od
korisnika prije pozivanja.

## Drugi jezici

Microsoft održava integracije toolboxa samo za **Python i .NET** , stoga ova
lekcija ne uključuje primjere za TypeScript, Java ili Rust. Za pozivanje toolboxa iz
drugog jezika upotrijebili biste običan MCP klijent za Streamable HTTP, dohvatili vlastiti
Entra token za `https://ai.azure.com/.default`i sami implementirali ugovor za vrijeme izvođenja
hostiranog agenta
([Upotreba toolboxa s hostiranim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Primjeri za druge jezike planirani su kada se to bude moglo pokazati bez
prilagođenog koda za prijavu.

## Otklanjanje poteškoća

| Simptom | Što provjeriti |
| --- | --- |
| HTTP 401 | Token je istekao ili je upotrijebljen pogrešan opseg. Dohvatite novi token za `https://ai.azure.com/.default`. |
| HTTP 403 | Postoje dvije provjere pristupa: vaš identitet koji poziva toolbox i toolbox koji poziva svaki nizvodni alat. Najprije provjerite projekt, verziju i svoju ulogu; pogledajte [Provjera autentičnosti toolboxa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Nema alata ili ih je manje nego što ste očekivali | Provjerite naziv toolboxa i sadrži li zadana verzija alate. Za MCP, A2A ili OpenAPI alate provjerite njihove veze i dopuštenja. Ugrađeni alati možda se još postavljaju; pričekajte nekoliko sekundi pa pokušajte ponovno. |
| Alati nove verzije ne pojavljuju se | Krajnja točka potrošača poslužuje samo zadanu verziju. [Promovirajte verziju](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ili je testirajte pomoću krajnje točke za razvojne programere. |
| Još nešto | Pratite [Rješavanje problema](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) i [dijagnosticiranje pogrešaka otkrivanja](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nikad ne uključujte tokene u zahtjeve za podršku. |

## Provjerite svoje razumijevanje

1. Koja je upravljana MCP krajnja točka: Foundry Toolkit ili Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit je proširenje za VS Code.*
2. Alat je označen `require_approval=always`. Hoće li toolbox odbiti
   `tools/call` koji nitko nije odobrio? *Ne. Kôd vašeg agenta mora pitati korisnika
   prvo.*
3. Zašto u agentima upotrebljavati krajnju točku potrošača? *Ona uvijek poslužuje zadanu
   verziju, pa možete promovirati novu verziju bez izmjene koda agenta.*

## Sažetak i sljedeći korak

Foundry toolbox objedinjuje mnoge vrste alata iza jedne MCP krajnje točke, uz prijavu
pomoću Microsoft Entra ID-a. Naveli ste njegove alate pomoću Inspectora i Pythona
a da nijedan od njih niste pokrenuli. Ne zaboravite [očistiti](#clean-up-when-you-finish),
a zatim se vratite na [put učenja](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->