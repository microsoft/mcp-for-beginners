# Čo je Foundry Toolbox?

**Voliteľné – vyžaduje cloud.** Táto lekcia nepatrí do bezplatnej úvodnej série.

**Úroveň:** Stredne pokročilá; voliteľná. **Odhadovaný čas:** 15 minút na
praktické kroky, ak už máte súpravu nástrojov; 30–45 minút vrátane
čítania. **Predpoklady:** [Vytvorenie klienta](../02-client/README.md),
[Kontrola a ladenie servera](../13-mcp-inspector/README.md), a
[Toolkit vs. Toolbox vs. most](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Voliteľná cesta:** Po lekcii [Kontrola a ladenie servera](../13-mcp-inspector/README.md);
sa vráťte na [vzdelávaciu cestu](../README.md#your-learning-path).

> [!WARNING]
> **Vyžaduje Azure (platené zdroje).** Potrebujete predplatné Azure,
> [projekt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> so súpravou nástrojov a nasadeným modelom. Tieto zdroje môžu byť spoplatnené
> počas celej doby, keď existujú. Ak postupujete podľa bezplatnej úvodnej série,
> túto lekciu preskočte; od tejto lekcie nezávisí nič z ďalšej časti kurzu.

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poznámka k hostovanému koncovému bodu:** Toto zameranie sa týka lokálneho kódu a
nástrojov v tomto kurze, nie hostovanej služby Microsoftu. Táto lekcia nepotvrdzuje, ktorú revíziu MCP používa hostovaný koncový bod Foundry Toolbox, a kurz tento koncový bod
netestoval voči
tejto revízii. `2026-07-28`Skôr než sa spoľahnete na akékoľvek `2026-07-28`
správanie, skontrolujte
[dokumentáciu Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
a verziu protokolu, ktorú váš klient skutočne dohodne; skript
[kroku 3](#step-3-list-tools-with-python) ju vypíše. Priebeh sledujte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po dokončení vykonajte vyčistenie

Táto lekcia iba číta údaje zo súpravy nástrojov, takže nevytvára žiadne zdroje. Ak ste
si vytvorili súpravu nástrojov alebo projekt iba kvôli tejto lekcii, potom ich odstráňte, aby ste
za ne ďalej neplatili:

1. Vymažte prístupový token zo svojho shellu (pozrite si [krok 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` v PowerShelli alebo `unset TOKEN` v bashe.
2. Odstráňte súpravu nástrojov pomocou
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` verzie 1.25 alebo novšej s `microsoft.foundry` rozšírením), alebo ju odstráňte
   na karte Toolboxes v Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Po odstránení súpravy nástrojov jej koncový bod prestane fungovať.
3. Ak ste vytvorili skupinu prostriedkov iba kvôli tejto lekcii, odstráňte ju
   na portáli Azure alebo spustite `azd down` z priečinka projektu, ktorý ju
   vytvoril. `azd down` Tým sa natrvalo odstráni všetko v danej skupine prostriedkov,
   preto tento príkaz nespúšťajte pre zdieľaný ani existujúci projekt. Pozrite si
   [Odstránenie prostriedkov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Čo sa naučíte

Na konci tejto lekcie budete vedieť:

- Vysvetliť, čo je súprava nástrojov Foundry a aké typy nástrojov môže združovať.
- Opísať, ako sa agenti pripájajú k súprave nástrojov.
- Prihlásiť sa pomocou Microsoft Entra ID a zobraziť nástroje súpravy pomocou MCP Inspector
  a klienta MCP v Pythone.
- Vysvetliť, prečo `require_approval=always` samo osebe nezastaví volanie nástroja.

## Toolkit, Toolbox a most sú rôzne veci

**Foundry Toolkit** je rozšírenie pre VS Code. **Foundry Toolbox** je spravovaný
koncový bod MCP v projekte Foundry; práve tomu sa venuje táto lekcia.
**Most MCP** v [lekcii 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
je vzor používaný v kurze, v ktorom váš vlastný kód odovzdáva nástroje MCP agentovi. Pozrite si
porovnávaciu [tabuľku](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) a
slovník [pojmov](../../00-Introduction/glossary.md#foundry-toolbox).

## Čo je súprava nástrojov?

Súprava [nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je výber nástrojov, ktoré Foundry sprístupňuje prostredníctvom **jedného koncového bodu kompatibilného s MCP
koncového bodu**. Vytvoríte ju raz v projekte Foundry a každý agent alebo klient MCP
s prístupom môže vyhľadať a používať jej nástroje. Prihlasovacie údaje jednotlivých nástrojov sú uložené
v pripojeniach projektu, nie v kóde agenta.

Každá zmena súpravy nástrojov vytvorí nemennú **verziu**. Prvá verzia
sa stane predvolenou `default_version`; neskoršie verzie treba pred sprístupnením agentom
povýšiť.

### Typy nástrojov, ktoré môže súprava združovať

Podľa [zoznamu podporovaných nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
môže jedna súprava nástrojov kombinovať:

- [Servery MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  vrátane [spravovaných serverov MCP využívajúcich priestory názvov konektorov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Ukážka**)
- [Nástroje OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Nástroje agent-agent (A2A) nástroje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Vyhľadávanie na webe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpret kódu, vyhľadávanie súborov, prehliadač
  automatizácia, Fabric IQ, Work IQ a nástroj pripomienok
- [Vyhľadávanie nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ktoré pridáva `tool_search` a `call_tool` pomocné nástroje pre veľké súpravy nástrojov
- [Zručnosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Ukážka**)

Niektoré nástroje agentov nemožno pridať do súpravy nástrojov vrátane
[volania funkcií](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nie každý typ nástroja je dostupný v každom regióne alebo s každým modelom.

## Ako sa súprava nástrojov pripája k agentom

Súprava nástrojov je server MCP, ku ktorému sa pristupuje cez Streamable HTTP. Volajúci odosielajú
token Bearer Microsoft Entra pre rozsah `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Textový opis:* agent alebo klient MCP odosiela požiadavky MCP s tokenom Entra na jeden koncový bod súpravy nástrojov. Súprava nástrojov presmeruje každé volanie na zodpovedajúci
server MCP, nástroj OpenAPI, agenta A2A alebo vstavaný nástroj, pričom použije prihlasovacie údaje
uložené v pripojeniach projektu.
Bežné spôsoby pripojenia:

Bežné spôsoby pripojenia:

- **Hostovaní agenti** s integráciami pre Python a .NET, ktoré spravuje Microsoft
  [integrácie pre Python a .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (pozrite si [hostovaných agentov](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** pomocou [Používanie Foundry Toolbox s LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Ľubovoľný klient MCP**, napríklad MCP Inspector alebo klient Python použitý v tejto
  lekcii na kontrolu nástrojov sprístupnených súpravou nástrojov.

Súprava nástrojov má dva [vzory koncových bodov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rola | Koncový bod | Použitie |
| --- | --- | --- |
| Spotrebiteľský | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Pripája agentov; vždy poskytuje `default_version` |
| Vývojársky | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testovanie konkrétnej verzie pred jej povýšením |

`{project_endpoint}` vyzerá takto
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Za schvaľovanie zodpovedá váš agent

Nástroj v súprave nástrojov možno označiť ako `require_approval=always`. Koncový bod **ne
blokuje** `tools/call` volanie daného nástroja: agent ho stále môže zavolať bez toho, aby sa kohokoľvek opýtal. Vlastný kód agenta musí používateľovi zobraziť názov nástroja a
argumenty, počkať na súhlas a až potom vykonať volanie. Samotná systémová výzva
to nevynucuje. Pozrite si
časť
[Vynútenie schvaľovania nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
pokyny na schvaľovanie v časti [Pridanie LLM do klienta](../03-llm-client/README.md),
a typované schvaľovanie v`yes` lekcii
[5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Zobrazenie zoznamu nástrojov ich nespúšťa. Príklady v tejto lekcii iba zobrazujú zoznam nástrojov.

## Skôr než začnete

Potrebujete:

- Existujúci projekt Foundry, ktorý už obsahuje súpravu nástrojov. Ak ju chcete vytvoriť, postupujte podľa pokynov v časti
  [Vytvorenie a správa súpravy nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  alebo v [stručnom úvode k súprave nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Rolu **Foundry User** v projekte
  ([predpoklady](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Rozhranie [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  prihlásené `az login` do tenanta, ktorému projekt patrí.
- Node.js 26.14.0 LTS pre MCP Inspector a Python 3.13 pre klienta Python.

### Získanie koncového bodu súpravy nástrojov

Použite **spotrebiteľský** koncový bod. Buď:

- Vo VS Code vyberte **Foundry Toolkit** na paneli Aktivita. V časti
  **Moje prostriedky**, rozbaľte svoj projekt a potom **Nástroje**. Na karte **Toolboxes**
  skopírujte hodnotu zo stĺpca **URL koncového bodu** .
- Alebo spustite `azd ai toolbox show <toolbox-name>` a zostavte URL podľa vyššie uvedeného
  spotrebiteľského vzoru.

Uložte ju do premennej prostredia. V PowerShelli:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

V bashe:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Krok 1: Prihlásenie a získanie tokenu

Inspector potrebuje token Bearer. Získajte krátkodobý token Entra pre Foundry a
uložte ho do premennej prostredia. Nikdy nevkladajte token do URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> S tokenom zaobchádzajte ako s heslom. Nevypisujte ho, nezdieľajte ani neukladajte do úložiska kódu.
> Tokeny zadané na príkazovom riadku sa môžu uložiť do histórie shellu alebo zoznamu
> procesov, preto po dokončení vymažte premennú (pozrite si
> [časť Vyčistenie](#clean-up-when-you-finish)).

## Krok 2: Zobrazenie nástrojov pomocou MCP Inspector

Spustite pripnuté rozhranie CLI Inspector voči súprave nástrojov. Odošle `tools/list` požiadavky MCP a
vypíše výsledok.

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

Každý nástroj vo výsledku má `name`, `description`, `inputSchema`a
a pri nástrojoch súpravy nástrojov aj `_meta.tool_configuration.require_approval` hodnotu. Inspector
pri vypisovaní odstraňuje citlivé hlavičky. Ďalšie možnosti Inspectora nájdete v časti
Pozrite si [Kontrola a ladenie servera](../13-mcp-inspector/README.md).

## Krok 3: Zobrazenie nástrojov pomocou Pythonu

Skript [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) sa prihlasuje pomocou
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, ktorý opätovne používa vašu `az login` reláciu. Pripojí sa k súprave nástrojov, zobrazí zoznam všetkých
nástrojov a vypíše názov každého nástroja, nastavenie schvaľovania a opis. Nikdy
nástroj nezavolá ani nevypíše token.

V priečinku `16-foundry-toolbox/python` spustite:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skript číta `TOOLBOX_ENDPOINT` z prostredia. Namiesto toho môžete skopírovať
`.env.example` do súboru `.env` a vložiť tam koncový bod; `.env` Git tento súbor ignoruje. Ak premenná chýba, skript sa zastaví ešte pred prihlásením.
Git. Ak premenná chýba, skript sa zastaví ešte pred prihlásením.

Základná časť skriptu odošle token v hlavičke a vyžiada si zoznam nástrojov:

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

`mode="auto"` umožňuje klientovi použiť starší postup nadviazania spojenia, keď ho server
potrebuje. Skript vypíše verziu protokolu, ktorú klient skutočne dohodol,
aby ste videli, ktorú verziu použila vaša súprava nástrojov.

Ukážkový výstup (je iba ilustračný; názvy nástrojov, verzia a opisy
sa budú líšiť):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Ak by `send_email` agent používal, jeho kód by sa pred zavolaním nástroja musel
opýtať používateľa.

## Iné jazyky

Microsoft spravuje integrácie súpravy nástrojov iba pre **Python a .NET** , preto táto
lekcia neobsahuje ukážky v TypeScripte, Jave ani Ruste. Ak chcete volať súpravu nástrojov z
iného jazyka, použite obyčajného klienta MCP Streamable HTTP, získajte vlastný
token Entra pre `https://ai.azure.com/.default`a sami implementujte kontrakt runtime hostovaného agenta
.
([Používanie súpravy nástrojov s hostovaným agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Ukážky pre iné jazyky sa plánujú, keď ich bude možné predviesť bez
vlastného prihlasovacieho kódu.

## Riešenie problémov

| Príznak | Čo skontrolovať |
| --- | --- |
| HTTP 401 | Platnosť tokenu vypršala alebo bol použitý nesprávny rozsah. Získajte nový token pre `https://ai.azure.com/.default`. |
| HTTP 403 | Kontrolujú sa dva typy prístupu: prístup vašej identity k súprave nástrojov a prístup súpravy nástrojov ku každému nadväzujúcemu nástroju. Najprv skontrolujte projekt, verziu a svoju rolu; pozrite si [Overenie súpravy nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Žiadne nástroje alebo menej nástrojov, než sa očakávalo | Skontrolujte názov súpravy nástrojov a overte, či predvolená verzia obsahuje požadované nástroje. Pri nástrojoch MCP, A2A alebo OpenAPI skontrolujte ich pripojenia a povolenia. Vstavané nástroje sa môžu ešte pripravovať; počkajte niekoľko sekúnd a skúste to znova. |
| Nástroje novej verzie sa nezobrazujú | Koncový bod pre konzumentov poskytuje iba predvolenú verziu. [Povýšte verziu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), alebo ju otestujte pomocou vývojárskeho koncového bodu. |
| Ešte niečo | Postupujte podľa [riešenia problémov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) a [diagnostiky zlyhaní pri zisťovaní](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Do žiadostí o podporu nikdy nezahrňujte tokeny. |

## Overte si, čo ste sa naučili

1. Ktorý je spravovaný koncový bod MCP: Foundry Toolkit alebo Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit je rozšírenie pre VS Code.*
2. Nástroj je označený `require_approval=always`. Odmietne toolbox
   `tools/call` ktorý nikto neschválil? *Nie. Kód vášho agenta sa musí opýtať používateľa
   najprv.*
3. Prečo v agentoch používať koncový bod pre konzumentov? *Vždy poskytuje predvolenú
   verziu, takže môžete povýšiť novú verziu bez zmeny kódu agenta.*

## Zhrnutie a ďalší krok

Foundry toolbox sprístupňuje rôzne typy nástrojov prostredníctvom jedného koncového bodu MCP po prihlásení
pomocou Microsoft Entra ID. Jeho nástroje ste vypísali pomocou Inspector a Python
bez toho, aby ste spustili čo i len jeden z nich. Nezabudnite [upratať](#clean-up-when-you-finish),
potom sa vráťte k [vzdelávacej ceste](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->