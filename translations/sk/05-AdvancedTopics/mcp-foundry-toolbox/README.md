# Vytvorenie hostovaného agenta pomocou Foundry Toolbox

**Voliteľné – vyžaduje cloud.** Táto lekcia nepatrí do bezplatnej začiatočníckej série.

**Fáza 5 · Pokročilé · Voliteľné.** **Odhadovaný čas:** 60–90 minút,
bez času potrebného na zriadenie cloudových zdrojov. **Predpoklad:**
[Čo je Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lekcia 3.16) a
[Integrácia MCP s agentmi Foundry](../mcp-foundry-agent-integration/README.md)
(lekcia 5.13).

> [!WARNING]
> **Vyžaduje Azure (platené zdroje).** Potrebujete predplatné Azure,
> [projekt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> s nástrojovou súpravou a nasadeným modelom. Tieto zdroje môžu počas svojej existencie generovať náklady
> Ak postupujete podľa bezplatnej začiatočníckej série, túto lekciu preskočte;
> od tejto lekcie nezávisí nič v ďalšom priebehu kurzu. Po dokončení postupujte podľa pokynov
> [Po dokončení vykonajte vyčistenie](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornenie k hostovanému koncovému bodu:** Tento cieľ sa vzťahuje na lokálny kód a
nástroje v tomto kurze, nie na hostovanú službu spoločnosti Microsoft. Táto lekcia nepotvrdzuje, ktorú revíziu MCP používa hostovaný koncový bod Foundry Toolbox, a kurz
tento koncový bod netestoval v porovnaní s
Toto koncové `2026-07-28`. Ukážky tu volajú nástrojovú súpravu
prostredníctvom knižníc agentov spoločnosti Microsoft, takže nevypisujú verziu protokolu.
Skôr než sa spoľahnete na akékoľvek `2026-07-28` správanie, pozrite si
[dokumentáciu Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
a spustite
[skript zoznamu v lekcii 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ktorý vypíše verziu dohodnutú s vašou nástrojovou súpravou. Priebeh si zaznamenajte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čo sa naučíte

Na konci tejto lekcie budete vedieť:

- Spustiť hostovaného agenta v jazyku Python alebo .NET, ktorý získava nástroje z nástrojovej súpravy
  .
- Ukázať, že `require_approval=always` samo osebe nezastaví volanie nástroja, a
  pridať kontrolu schválenia na strane volajúceho, ktorá sa najprv opýta používateľa.
- Pripnúť agenta ku konkrétnej verzii nástrojovej súpravy a vysvetliť, ako funguje nasadzovanie nových verzií.
- Vysvetliť, kedy zapnúť vyhľadávanie nástrojov pri veľkej nástrojovej súprave.
- Opísať, ako sa nástrojová súprava prihlasuje do nadväzujúceho nástroja v mene používateľa.

## Toolkit, Toolbox a mostík sú rôzne veci

**Foundry Toolkit** je rozšírenie pre VS Code, ktoré dokáže vygenerovať východiskový kód pre
nástrojovú súpravu. **Foundry Toolbox** je spravovaný koncový bod MCP používaný v tejto lekcii. Rozhranie
**mostíka MCP** v [lekcii 5.13](../mcp-foundry-agent-integration/README.md) predstavuje
vzor kurzu, pri ktorom váš vlastný kód odovzdáva nástroje MCP agentovi. Pozrite si
[porovnávaciu tabuľku](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
a heslá v slovníku pre
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) a
[mostík MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Ako spolu ukážky fungujú

Každá ukážka obsahuje dva programy:

- A **hostovaný agent** ktorý poskytuje protokol Responses na adrese
  `http://localhost:8088`. K vašej nástrojovej súprave sa pripája cez MCP pomocou tokenu
  Microsoft Entra a umožňuje modelu vyberať nástroje.
- Malý **volajúci program** ktorý odošle agentovi otázku. Keď chce agent
  spustiť nástroj vyžadujúci schválenie, volajúci program zobrazí názov nástroja a
  argumenty a opýta sa vás `y/N` skôr, než sa čokoľvek spustí.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Textový opis:* položíte otázku volajúcemu programu a ten ju odošle
hostovanému agentovi. Agent vypíše nástroje nástrojovej súpravy. Keď model vyberie
nástroj vyžadujúci schválenie, agent namiesto jeho zavolania vráti žiadosť o schválenie.
Volajúci program vám zobrazí názov nástroja a argumenty a požiada o `y`.
Odošle vašu odpoveď späť v rámci tej istej konverzácie. Agent zavolá nástroj
iba vtedy, ak ste ho schválili; inak odpovie bez použitia nástroja.

| Jazyk | Hostovaný agent | Volajúci program | Kontrola schválenia |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Postup nastavenia a spustenia nájdete v súbore [README pre Python](python/README.md) a v súbore
[README pre .NET](dotnet/README.md).

## Schválenie musí riešiť váš kód

V nástrojovej súprave môžete nástroj označiť ako `require_approval=always`
([Konfigurovať require_approval pri nástroji](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Toto nastavenie je **metadátový údaj**. Koncový bod MCP nástrojovej súpravy **neblokuje volanie**
`tools/call` tohto nástroja, takže agent ho môže naďalej zavolať bez toho, aby sa niekoho opýtal. Ani veta v systémovej výzve, napríklad „vždy sa najprv opýtaj“,
nič nevynucuje. Kód, ktorý spúšťa agenta, musí pozastaviť vykonávanie, opýtať sa
používateľa a pokračovať až po kladnej odpovedi. Pozrite si
Vynútenie schválenia nástrojov
[.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Rámce agentov pomáhajú, no samy osebe kontrolu nevykonávajú:

- V Pythone `FoundryToolbox` načíta `require_approval` metadáta
  nástroja, keď nenastavíte `approval_mode`, a zmení volanie tohto nástroja na
  `mcp_approval_request`.
- V .NET `AddFoundryToolboxes` obalí `always` nástroje tak, aby vytvárali
  žiadosť o schválenie namiesto spustenia.

Oba prístupy iba **vytvoria** žiadosť. Stále ju musí niekto zobraziť používateľovi
a odoslať späť odpoveď. V týchto ukážkach to robí volajúci program a rozhodnutie
vykonáva jedna malá funkcia, ktorú môžete otestovať:

- Schváli iba vtedy, keď zadáte `y` alebo `yes`.
- V opačnom prípade **zamietne** všetko ostatné vrátane prázdneho riadka.
- Zamietne **žiadosť** aj vtedy, keď sa nemá koho opýtať (napríklad keď je vstup presmerovaný alebo keď sa
  program spúšťa v CI).
- Zamietne **žiadosť** ktorú nedostal, alebo ktorej chýba názov nástroja či
  argumenty, ktoré nie sú objektom JSON.
- Odošle odpoveď ako `mcp_approval_response` s príslušným
  `approval_request_id`, v rámci tej istej konverzácie (`previous_response_id`).

Python (`approval.py`, skrátená verzia; úplná verzia vypíše aj dôvod zamietnutia):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) sa riadi rovnakými pravidlami v `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Nevypínajte ukladanie odpovedí.** Hostovaný agent uchováva každú čakajúcu
> žiadosť o schválenie, aby mohol priradiť vašu odpoveď k nej. Ak volajúci program odošle
> `"store": false`, hostiteľ v Pythone tento stav neuloží a vašu
> `mcp_approval_response` odpoveď nebude možné priradiť. Ukážky nikdy nenastavujú `store`.

Learn odporúča používať `require_approval: never` ak vaše prostredie nedokáže pozastaviť vykonávanie,
získať odpoveď a pokračovať. Tieto ukážky to dokážu, preto ponechávajú
`always`. Porovnajte to s ďalšími materiálmi kurzu o schvaľovaní:

- Pokyny na schvaľovanie v lekcii [Pridanie LLM do klientskej aplikácie](../../03-GettingStarted/03-llm-client/README.md).
- Schvaľovanie s typovaným vstupom`yes` v lekcii [5.13](../mcp-foundry-agent-integration/README.md).
- [Schvaľovanie musí riešiť váš agent](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  v lekcii 3.16.
- Modul [zabezpečenia](../../02-Security/README.md).

## Pripnutie verzie nástrojovej súpravy

Každá zmena nástrojovej súpravy vytvorí novú, nemennú **verziu**
([Správa verzií nástrojovej súpravy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Prvá verzia sa stane `default_version`verziou nástrojovej súpravy. Neskoršie verzie sa k agentom
nedostanú, kým jednu
[nepovýšite na predvolenú](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Nástrojová súprava má dva koncové body
([Získanie koncového bodu MCP nástrojovej súpravy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rola | Koncový bod | Správanie |
| --- | --- | --- |
| Používateľ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Vždy poskytuje aktuálnu `default_version` |
| Vývojár | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Poskytuje presne túto verziu |

Vyberte si ten, ktorý vám vyhovuje
([Vyberte koncový bod nástrojovej súpravy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Používajte predvolenú verziu** (koncový bod pre používateľov). Povýšením na novú verziu sa zmenia
  nástroje vášho agenta bez opätovného nasadenia. Obe ukážky to takto robia predvolene.
- **Pripnutie verzie** (koncový bod pre vývojárov). Nástrojová výbava agenta zostane rovnaká
  dovtedy, kým nezmeníte jeho konfiguráciu. Použite tento spôsob na otestovanie verzie pred jej
  povýšením alebo na postupné zavádzanie zmien pre jednotlivých agentov.

V ukážke v Pythone pripnete verziu nastavením `TOOLBOX_ENDPOINT` na
koncový bod pre vývojárov; toto nastavenie má prednosť pred `TOOLBOX_NAME`. Ukážka v .NET
používa `AddFoundryToolboxes` s názvom nástrojovej súpravy, čím sa pripája ku koncovému bodu pre používateľov
a používa predvolenú verziu.

## Vyhľadávanie nástrojov vo veľkej nástrojovej súprave

Keď nástrojová súprava obsahuje veľa nástrojov, odosielanie všetkých ich opisov modelu
zbytočne spotrebúva kontext a zvyšuje pravdepodobnosť nesprávnych volieb.
[Vyhľadávanie nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
tento problém rieši. Pridajte `{"type": "toolbox_search"}` do nástrojovej súpravy alebo vyberte možnosť **Vyhľadávanie
nástrojov** v Foundry Toolkit. Potom `tools/list` skryje nástroje nástrojovej súpravy a
namiesto nich vráti dva pomocné nástroje
([Ako funguje vyhľadávanie nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` prijíma otázku v prirodzenom jazyku `query` a voliteľný parameter `limit`
  (predvolene 5, maximálne 10) a vracia definície najvhodnejších nástrojov
  zoradené pomocou BM25.
- `call_tool` spúšťa nájdený nástroj podľa názvu.

Learn odporúča vyhľadávanie nástrojov, ak má nástrojová súprava viac než 10 až 15 nástrojov. Ak chcete, aby sa dôležité nástroje dali ľahko nájsť, nastavte
alebo `pin` pri nástroji `additional_search_text` .
([Presnejšie vyhľadávanie nástrojov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Schvaľovanie sa stále uplatňuje: kontrola volajúceho programu zobrazuje **skutočný** názov nástroja a
argumenty v žiadosti o schválenie, preto si ich pred schválením pozorne prečítajte. Pri použití vyhľadávania nástrojov netreba v ukážkach meniť kód.
`call_tool` Ukážky na použitie vyhľadávania nástrojov nevyžadujú žiadne zmeny kódu.

## Prihlásenie v mene používateľa

Váš agent sa do nástrojovej súpravy vždy prihlasuje vlastnou identitou Entra (vaše
poverenie vývojára pri lokálnom spustení). Niektoré nadväzujúce nástroje tiež potrebujú
vedieť, **ktorý používateľ** odosiela požiadavku, napríklad aby mohli čítať iba jeho poštu alebo
súbory. Toto nastavujete v rámci **pripojenia projektu**, nástroja, nie v kóde
agenta ([Konfigurácia delegovania používateľa Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Vyberte typ overenia pre pripojenie
([Výber typu overenia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Typ overenia | Kto vykonáva akciu | Poznámky |
| --- | --- | --- |
| `UserEntraToken` | Foundry alebo identita agenta konajúca v mene používateľa | Používa kontext používateľa z prichádzajúcej požiadavky agenta |
| `AgentOnBehalfOfUser` (**Ukážka**) | Identita agenta konajúca v mene používateľa | Vyžaduje schému `AgentBlueprint` koncového bodu |
| `OAuth2` | Používateľ sa počas konverzácie prihlasuje do nástroja | Používateľ udeľuje súhlas cez samostatný OAuth proces |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Textový opis:* používateľ sa prihlási do klientskej aplikácie, ktorá odošle
požiadavku hostovanému agentovi. Agent zavolá nástrojovú súpravu vlastným tokenom a
ID volania z požiadavky. Nástrojová súprava vyhľadá pripojenie nástroja, získa
delegovaný token daného používateľa a zavolá nadväzujúci nástroj. Nástroj vráti
iba údaje, ktoré daný používateľ môže vidieť.

Nezabudnite na tieto pravidlá:

- Integrácie hostovaného agenta odovzdávajú nástrojovej súprave ID volania z požiadavky za
  vás (v hlavičke `x-agent-foundry-call-id` požiadavky). Nikdy ho nezapisujte napevno ani ho opakovane nepoužívajte
  z inej požiadavky.
- [Nástroje OpenAPI nepodporujú odovzdávanie identity OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  ani v nástrojovej súprave. Použite anonymné overenie, overenie pomocou kľúča alebo spravovanej identity
  .
- Testujte s dvoma rôznymi používateľmi a overte, že každý vidí iba svoje vlastné údaje.
  Nezapisujte tokeny ani odkazy na udelenie súhlasu do protokolov.

Viac informácií o týchto pojmoch nájdete v témach
[Možnosti delegovania používateľa](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
a
[Pripojenie agenta k nástrojovej súprave](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Funkcie vo verzii Preview

Tieto funkcie nástrojovej súpravy sú vo verzii **Preview**. Môžu sa zmeniť a nemusia byť
dostupné vo všetkých oblastiach:

- **Zručnosti** (**Ukážka**):
  [Zručnosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Spravované konektory** (**Ukážka**): spravované servery MCP využívajúce
  [priestory názvov konektorov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Dlhodobé úlohy** (**Ukážka**):
  [Dlhodobé operácie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn prepája túto funkciu so špecifikáciou MCP `2025-11-25`Tento kurz
  nebol testovaný v porovnaní s `2026-07-28`; pozri
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** overovanie (**Ukážka**): pozri
  [Prihlásenie v mene používateľa](#sign-in-on-the-users-behalf).

Ukážky nezávisia od žiadnej funkcie vo verejnej ukážke.

## Spustenie ukážok

1. Vytvorte alebo znova použite toolbox aspoň s jedným nástrojom. Ak chcete overiť, či kontrola schválenia
   funguje, označte jeden nástroj `require_approval=always`. Postupujte podľa
   [Získanie koncového bodu toolboxu](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   v lekcii 3.16.
2. Postupujte podľa [súboru README pre Python](python/README.md) alebo podľa
   [súboru README pre .NET](dotnet/README.md) na nastavenie `.env`, spustenie agenta a spustenie
   volajúcej aplikácie.
3. Položte otázku, ktorá vyžaduje nástroj schvaľovania. Najprv odpovedzte `n` nie
   a potvrďte, že sa nástroj nespustí. Potom sa opýtajte znova a odpovedzte `y`.
4. Spustite offline testy. Overujú pravidlá schvaľovania bez Azure.

## Iné jazyky

Microsoft udržiava integrácie toolboxu iba pre **Python a .NET** iba, preto táto
lekcia neobsahuje ukážky pre TypeScript, Java ani Rust. Iný jazyk
by vyžadoval obyčajného klienta MCP Streamable HTTP, vlastné prihlásenie Entra na
`https://ai.azure.com/.default`a vlastnú implementáciu zmluvy
runtime hostovaného agenta
([Použitie toolboxu s hostovaným agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Ukážky pre iné jazyky sú naplánované. Čakajú na testovanie podľa
špecifikácie MCP `2026-07-28`; priebeh sledujte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po dokončení vykonajte vyčistenie

Odstráňte vytvorené prostriedky, aby ste za ne ďalej neplatili. Použite
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` verziu 1.25 alebo novšiu s rozšírením `microsoft.foundry` rozšírením):

1. Zastavte lokálneho agenta (Ctrl+C) a odstráňte svoj `.env`
   súbor. Ak ste spustili hostiteľa Pythonu, môžete odstrániť aj jeho priečinok s lokálnym stavom
   (`~/.agentserver/state_stores`, prípadne priečinok v `AGENTSERVER_STATE_ROOT`).
2. Odstráňte toolbox. Jeho koncový bod potom prestane fungovať:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ak je toolbox deklarovaný vo vašom `azure.yaml`, `azd deploy --all`
   vytvorí sa znova; odstráňte ho aj z `azure.yaml` .
3. Odstráňte všetky pripojenia, ktoré ste vytvorili iba pre túto lekciu:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ak `azd` ste vytvorili projekt Foundry pre túto lekciu, spustite `azd down` v
   tomto priečinku. Natrvalo sa tým odstráni skupina prostriedkov projektu aj
   všetko, čo obsahuje, preto tento príkaz nespúšťajte pre zdieľaný projekt. Ak ste vybrali
   už **existujúci** projekt, `azd down` ponechá projekt, jeho skupinu prostriedkov
   a všetkých nasadených hostovaných agentov na mieste; odstráňte tie, ktoré už nepotrebujete
   samostatne (napríklad na portáli Foundry).
5. Ak ste vytvorili skupinu prostriedkov iba pre túto lekciu, môžete ju odstrániť aj na
   portáli Azure.

Pozrite si tému [Vyčistenie prostriedkov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Riešenie problémov

| Príznak | Čo skontrolovať |
| --- | --- |
| Agent sa ukončí s chybou o chýbajúcom nastavení | Skopírujte `.env.example` do `.env` a vyplňte všetky hodnoty. |
| HTTP 401 alebo 403 z toolboxu | Znova sa prihláste pomocou `az login`a skontrolujte svoju rolu v projekte. Pozrite si tému [Overenie agenta pri prístupe k toolboxu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent sa spustí, ale nemá žiadne nástroje | Skontrolujte `TOOLBOX_NAME` a overte, či predvolená verzia obsahuje nástroje. Pozrite si tému [Riešenie problémov s pripojením](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nezobrazí sa výzva na schválenie | Nástroj nie je označený ako `require_approval=always` vo verzii, ktorú používa agent. Skontrolujte verziu alebo ju pripnite. |
| Odpoveď na schválenie sa odmieta | Volajúca aplikácia odoslala odpoveď v novej konverzácii alebo bolo úložisko vypnuté. Odošlite ju spolu s `previous_response_id` a nenastavujte `store` na `false`. |
| Volajúca aplikácia zamieta požiadavku bez opýtania | Vstup nie je interaktívny (presmerovaný alebo v prostredí CI). Spustite volajúcu aplikáciu v termináli. |
| Čokoľvek iné | Pozrite si [riešenie problémov v lekcii 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) a [riešenie problémov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Do žiadostí o podporu nikdy nevkladajte tokeny. |

## Overte si svoje znalosti

1. Nástroj je označený ako `require_approval=always`. Čo zabráni neschválenému volaniu?
   *Váš kód: volajúca aplikácia sa opýta používateľa a schváli volanie iba v prípade výslovného súhlasu.
   Koncový bod toolboxu volanie neblokuje.*
2. Volajúca aplikácia sa spúšťa v prostredí CI bez terminálu. Čo má urobiť kontrola schválenia?
   *Zamietnuť volanie.*
3. Vytvorili ste verziu toolboxu 3, ale agenti stále používajú verziu 2. Prečo?
   *Verzia 3 nie je nastavená ako predvolená. Nastavte ju ako predvolenú alebo pripnite agentov ku koncovému bodu pre vývojárov pre
   verziu 3.*
4. Kedy by ste mali zapnúť vyhľadávanie nástrojov? *Keď má toolbox veľa nástrojov (Learn
   odporúča viac ako 10 až 15).*

## Zhrnutie a ďalší krok

Spustili ste hostovaného agenta, ktorý získava nástroje z toolboxu Foundry, a
pridali ste do vlastného kódu kontrolu schválenia, pretože toolbox schválenie nevynucuje
`require_approval`. Videli ste tiež, ako pripínať verzie, vyhľadávať vo veľkých toolboxoch,
a prihlasovať sa v mene používateľa. Nezabudnite [vyčistiť prostriedky](#clean-up-when-you-finish),
a potom sa vrátiť na [prehľad rozšírených tém](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->