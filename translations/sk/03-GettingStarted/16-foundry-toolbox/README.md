# Čo je Foundry Toolbox?

**Voliteľné – vyžaduje cloud.** Táto lekcia nepatrí do bezplatnej začiatočníckej cesty.

**Úroveň:** Stredne pokročilá; voliteľná. **Odhadovaný čas:** 15 minút na
praktické kroky, ak už máte súpravu nástrojov; 30–45 minút vrátane
čítania. **Predpoklady:** [Vytvorenie klienta](../02-client/README.md),
[Kontrola a ladenie servera](../13-mcp-inspector/README.md), a
[Toolkit, Toolbox a most](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Voliteľná cesta:** Po lekcii [Kontrola a ladenie servera](../13-mcp-inspector/README.md);
sa vráťte na [vzdelávaciu cestu](../README.md#your-learning-path).

> [!WARNING]
> **Vyžaduje platené zdroje Azure (platené zdroje).** Potrebujete predplatné Azure, projekt
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> so súpravou nástrojov a nasadeným modelom. Tieto zdroje môžu byť spoplatnené
> počas celej doby ich existencie. Ak postupujete podľa bezplatnej začiatočníckej
> cesty, túto lekciu preskočte; od nej nezávisí nič z nasledujúceho kurzu.

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornenie k hostovanému koncovému bodu:** Toto zameranie sa týka lokálneho kódu a
nástrojov v tomto kurze, nie hostovanej služby spoločnosti Microsoft. Táto lekcia nepotvrdzuje, ktorú revíziu MCP používa hostovaný koncový bod Foundry Toolbox, a kurz tento koncový bod
netestoval voči
. Skôr než sa spoľahnete na nejaké `2026-07-28`správanie, skontrolujte `2026-07-28`
dokumentáciu Foundry Toolbox
[a verziu protokolu, ktorú váš klient skutočne vyjedná; skript v](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
kroku 3
[ju vypíše. Sledujte svoj pokrok v](#step-3-list-tools-with-python) priebehu
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po dokončení vykonajte čistenie

Táto lekcia iba číta zo súpravy nástrojov, takže nevytvára žiadne zdroje. Ak ste
vytvorili súpravu nástrojov alebo projekt len pre túto lekciu, potom ich odstráňte, aby ste
za ne už neplatili:

1. Vymažte prístupový token zo svojho prostredia (pozrite si [krok 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` v prostredí PowerShell alebo `unset TOKEN` v prostredí bash.
2. Odstráňte súpravu nástrojov pomocou nástroja
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` verzie 1.25 alebo novšej s rozšírením `microsoft.foundry` alebo ju odstráňte)na karte Toolboxes v Foundry Toolkit:
   Po odstránení súpravy nástrojov jej koncový bod prestane fungovať.

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ak ste vytvorili skupinu prostriedkov iba pre túto lekciu, odstráňte ju
3. na portáli Azure alebo spustite príkaz
   z priečinka projektu, ktorý ju `azd down` vytvoril.
   natrvalo odstráni všetko v tejto skupine prostriedkov, `azd down` preto ho nespúšťajte pre zdieľaný ani existujúci projekt. Pozrite si
   Odstránenie prostriedkov
   [Čo sa naučíte](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Na konci tejto lekcie budete vedieť:

Vysvetliť, čo je súprava nástrojov Foundry a aké typy nástrojov môže združovať.

- Opísať, ako sa agenti pripájajú k súprave nástrojov.
- Prihlásiť sa pomocou Microsoft Entra ID a zobraziť nástroje súpravy nástrojov pomocou MCP Inspector
- a klienta MCP v jazyku Python.
  Vysvetliť, prečo samotné
- nezastaví volanie nástroja. `require_approval=always` Toolkit, Toolbox a most sú rôzne veci

## Foundry Toolkit

**je rozšírenie pre VS Code.** Foundry Toolbox **je spravovaný** koncový bod MCP v projekte Foundry; práve jemu je venovaná táto lekcia. Naopak,
most MCP
**v** lekcii 5.13 [je vzor používaný v kurze, pri ktorom váš vlastný kód odovzdáva nástroje MCP agentovi. Pozrite si](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
porovnávaciu tabuľku
a [slovník](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) Čo je súprava nástrojov?
A [súprava nástrojov](../../00-Introduction/glossary.md#foundry-toolbox).

## je kurátorovaný súbor nástrojov, ktoré Foundry sprístupňuje prostredníctvom

jedného koncového bodu kompatibilného s MCP [. Vytvoríte ju raz v projekte Foundry a každý agent alebo klient MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
s prístupom ju môže vyhľadať a používať jej nástroje. Údaje poverení pre každý nástroj sú uložené **v pripojeniach projektu, nie v kóde vášho agenta.
Každá zmena súpravy nástrojov vytvorí nemennú**. verziu
. Prvá verzia sa
stane predvolenou; neskoršie verzie musíte pred sprístupnením agentom

povýšiť. **Typy nástrojov, ktoré môže súprava združovať**. Podľa
zoznamu podporovaných nástrojov `default_version`môže jedna súprava nástrojov kombinovať:
servery MCP

### vrátane

spravovaných serverov MCP využívajúcich priestory názvov konektorov [Ukážka](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
nástroje OpenAPI

- [nástroje agent-agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  A2A [nástroje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Vyhľadávanie na webe**)
- [Foundry IQ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Azure AI Search (, interpret kódu, vyhľadávanie súborov, prehliadač) automatizácia, Fabric IQ, Work IQ a nástroj pripomienok](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Vyhľadávanie nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- ktoré pridáva (a)pomocné nástroje pre veľké súpravy nástrojov
  Zručnosti
- [Ukážka](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  Niektoré nástroje agentov nemožno zahrnúť do súpravy nástrojov vrátane `tool_search` volania funkcií `call_tool` . Nie každý typ nástroja je dostupný v každej oblasti alebo s každým modelom.
- [Ako sa súprava nástrojov pripája k agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Súprava nástrojov je server MCP, ku ktorému sa pristupuje cez Streamable HTTP. Volajúci odosielajú**)

nosný token Microsoft Entra pre rozsah
[.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Textový opis

## agent alebo klient MCP odosiela požiadavky MCP s tokenom Entra na jeden koncový bod súpravy nástrojov. Súprava nástrojov presmeruje každé volanie na zodpovedajúci

server MCP, nástroj OpenAPI, agenta A2A alebo vstavaný nástroj pomocou poverení
uložených v pripojeniach projektu. `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Bežné spôsoby pripojenia::* Hostovaní agenti
s integráciami pre Python a .NET, ktoré spravuje Microsoft
pozrite si
hostovaní agenti

LangChain

- **s** Používanie Foundry Toolbox s LangChain
  [Akýkoľvek klient MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (napríklad MCP Inspector alebo klient v jazyku Python z tejto [lekcie, na kontrolu nástrojov sprístupnených súpravou nástrojov.](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **Súprava nástrojov má dva** vzory koncových bodov [Úloha](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Koncový bod**, Použitie
  Spotrebiteľ

Pripájajte agentov; vždy poskytuje [Vývojár](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Otestujte konkrétnu verziu pred jej povýšením | vyzerá takto | Schvaľovanie je úlohou vášho agenta |
| --- | --- | --- |
| Nástroj v súprave nástrojov možno označiť ako | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | . Koncový bod `default_version` |
| nezablokuje | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | jeho používanie: agent ho stále môže zavolať bez toho, aby sa kohokoľvek opýtal. Vlastný kód agenta musí používateľovi zobraziť názov nástroja a |

`{project_endpoint}` argumenty, počkať na súhlas a až potom vykonať volanie. Samotná systémová výzva
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### toto nevynucuje. Pozrite si

Vynútenie schválenia nástrojov `require_approval=always`pokyny k schvaľovaniu v časti **Pridanie LLM do klienta
a typované** `tools/call` schvaľovanie v
lekcii 5.13
. Zobrazenie nástrojov v zozname ich nespúšťa. Príklady v tejto lekcii iba vypisujú nástroje.
Skôr než začnete
[Potrebujete:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
Existujúci projekt Foundry, ktorý už má súpravu nástrojov. Ak ju chcete vytvoriť, postupujte podľa pokynov v časti [Vytvorenie a správa súpravy nástrojov](../03-llm-client/README.md),
alebo v`yes` stručnom úvode k súprave nástrojov
[Rolu](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Foundry User

## v projekte

predpokladov

- Azure CLI
  [prihlásené pomocou](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  do tenanta, ktorý vlastní projekt. [Node.js 26.14.0 LTS pre MCP Inspector a Python 3.13 pre klienta v jazyku Python.](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Získanie koncového bodu súpravy nástrojov **Použite koncový bod** pre spotrebiteľa
  ([. Môžete:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Vo VS Code vybrať [Foundry Toolkit](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  na paneli aktivít. V časti `az login` Moje zdroje
- rozbaľte svoj projekt a potom položku

### Nástroje

Na karte **Toolboxes** skopírujte hodnotu zo stĺpca

- URL koncového bodu **.** Alebo spustite
  **a zostavte URL podľa vyššie uvedeného vzoru pre spotrebiteľa.**, Uložte ho do premennej prostredia. V prostredí PowerShell: **V prostredí bash:**. Krok 1: Prihlásenie a získanie tokenu **Inspector potrebuje nosný token. Získajte krátkodobý token Entra pre Foundry a**
  uložte ho do premennej prostredia. Nikdy nevkladajte token do URL. **PowerShell:** bash:
- S tokenom zaobchádzajte ako s heslom. Nevypisujte ho, nezdieľajte ani nezapisujte do úložiska kódu. `azd ai toolbox show <toolbox-name>` Tokeny zadané na príkazovom riadku sa môžu uložiť do histórie shellu alebo do zoznamov procesov,
  preto po dokončení vymažte premennú

pozrite si

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

časť Odstránenie

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Krok 2: Zobrazenie nástrojov pomocou MCP Inspector

Spustite pripnuté CLI nástroja Inspector voči súprave nástrojov. Odošle
a

vypíše výsledok.

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

PowerShell:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> bash:
> Každý nástroj vo výsledku má
> , (,
> [a](#clean-up-when-you-finish)).

## , ako aj

hodnotu, ak ide o nástroj súpravy nástrojov. Nástroj `tools/list` Inspector pri vypisovaní skryje citlivé hlavičky. Ďalšie možnosti nástroja Inspector nájdete v časti
Kontrola a ladenie servera

Krok 3: Zobrazenie nástrojov pomocou Pythonu

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

Skript

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

sa prihlasuje pomocou `name`, ktorý opätovne využíva vašu `description`reláciu. Pripojí sa k súprave nástrojov, vypíše všetky `inputSchema`nástroje a pri každom vypíše názov, nastavenie schvaľovania a opis. Nikdy
nástroj nezavolá ani nevypíše token. `_meta.tool_configuration.require_approval` Z priečinka
:
Skript načíta [z prostredia. Namiesto toho môžete skopírovať](../13-mcp-inspector/README.md).

## do

a vložiť tam koncový bod; [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) ignoruje
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
Git. Ak premenná chýba, skript sa zastaví ešte pred prihlásením. `az login` Jadro skriptu odošle token v hlavičke a vyžiada si zoznam nástrojov:
umožňuje klientovi použiť starší spôsob nadviazania spojenia, ak ho server potrebuje.
Skript vypíše verziu protokolu, ktorú klient skutočne vyjednal, takže uvidíte, ktorú verziu použila vaša súprava nástrojov.

Príklad výstupu `16-foundry-toolbox/python` je len ilustračný; názvy nástrojov, verzia a opisy sa

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

budú líšiť `TOOLBOX_ENDPOINT` Ak by agent používal
`.env.example` , jeho kód by sa pred zavolaním nástroja musel opýtať `.env` používateľa. `.env` Iné jazyky
Microsoft spravuje integrácie súprav nástrojov iba pre

Python a .NET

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

`mode="auto"` , preto táto
lekcia neobsahuje ukážky v jazykoch TypeScript, Java ani Rust. Na volanie súpravy nástrojov z
iného jazyka by ste použili obyčajného klienta MCP Streamable HTTP, získali vlastný

token Entra pre (a sami implementovali kontrakt prostredia hostovaného agenta
.):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Používanie súpravy nástrojov s hostovaným agentom `send_email` Ukážky pre ďalšie jazyky sú naplánované, keď ich bude možné predviesť bez
vlastného prihlasovacieho kódu.

## Riešenie problémov

Príznak **Čo skontrolovať** HTTP 401
Token vypršal alebo bol použitý nesprávny rozsah. Získajte nový token pre
HTTP 403
Kontrolujú sa dva prístupy: vaša identita pri volaní súpravy nástrojov a prístup súpravy nástrojov k jednotlivým nadväzujúcim nástrojom. Najprv skontrolujte projekt, verziu a svoju rolu; pozrite si `https://ai.azure.com/.default`Overovanie v súprave nástrojov
Žiadne nástroje alebo ich je menej, než sa očakáva
([Skontrolujte názov súpravy nástrojov a overte, či predvolená verzia obsahuje dané nástroje. Pri nástrojoch MCP, A2A alebo OpenAPI skontrolujte ich pripojenia a povolenia. Vstavané nástroje sa ešte môžu pripravovať; počkajte niekoľko sekúnd a skúste to znova.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Kontrola ďalších možností
sa nachádza v časti

## Kontrola a ladenie servera

| Ďalšie jazyky | Microsoft spravuje integrácie súpravy nástrojov iba pre |
| --- | --- |
| Python a .NET | , preto táto lekcia neobsahuje ukážky pre TypeScript, Java ani Rust. Ak chcete volať súpravu nástrojov z iného jazyka, použite obyčajného klienta MCP Streamable HTTP, získajte vlastný token Entra pre `https://ai.azure.com/.default`. |
| a sami implementujte kontrakt prostredia hostovaného agenta | Používanie súpravy nástrojov s hostovaným agentom [Ukážky pre ďalšie jazyky sú naplánované na čas, keď ich bude možné predviesť bez vlastného prihlasovacieho kódu.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Riešenie problémov | Príznak |
| Nástroje novej verzie sa nezobrazujú | Koncový bod pre spotrebiteľov poskytuje iba predvolenú verziu. [Povýšte verziu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), alebo ju otestujte pomocou vývojárskeho koncového bodu. |
| Ešte niečo | Pozrite si [riešenie problémov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) a [diagnostiku zlyhaní zisťovania](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Do žiadostí o podporu nikdy nevkladajte tokeny. |

## Overte si svoje vedomosti

1. Ktorý z nich je spravovaný koncový bod MCP: Foundry Toolkit alebo Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit je rozšírenie pre VS Code.*
2. Nástroj je označený `require_approval=always`. Odmietne toolbox
   `tools/call` ktorý nikto neschválil? *Nie. Kód vášho agenta musí najprv požiadať používateľa
   najprv.*
3. Prečo v agentoch používať koncový bod pre spotrebiteľov? *Vždy poskytuje predvolenú
   verziu, takže môžete povýšiť na novú verziu bez zmeny kódu agenta.*

## Zhrnutie a ďalší krok

Foundry toolbox zhromažďuje rôzne druhy nástrojov za jedným koncovým bodom MCP po prihlásení
pomocou Microsoft Entra ID. Nástroje ste zobrazili pomocou Inspector a Pythonu
bez toho, aby ste niektorý z nich spustili. Nezabudnite [vyčistiť prostredie](#clean-up-when-you-finish),
a potom sa vrátiť na [vzdelávaciu cestu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->