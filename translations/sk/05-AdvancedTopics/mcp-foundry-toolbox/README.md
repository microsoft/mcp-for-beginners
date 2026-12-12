# Vytvorenie hostovaného agenta pomocou Foundry Toolbox

**Voliteľné – vyžaduje cloud.** Táto lekcia nie je súčasťou bezplatnej začiatočníckej série.

**Etapa 5 · Pokročilé · Voliteľné.** **Odhadovaný čas:** 60 – 90 minút,
bez započítania zriaďovania cloudových prostriedkov. **Predpoklad:**
[Čo je Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lekcia 3.16) a
[Integrácia MCP s agentmi Foundry](../mcp-foundry-agent-integration/README.md)
(lekcia 5.13).

> [!WARNING]
> **Vyžaduje Azure (platené prostriedky).** Potrebujete predplatné Azure,
> [projekt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> s nástrojmi Toolbox a nasadený model. Tieto prostriedky môžu počas používania
> generovať náklady. Ak sledujete bezplatnú začiatočnícku sériu, túto lekciu
> vynechajte; od nej nezávisí nič z nasledujúcej časti kurzu. Po dokončení postupujte podľa pokynov
> [Po dokončení všetko vyčistite](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poznámka k hostovanému koncovému bodu:** Tento cieľ sa vzťahuje na lokálny kód a
nástroje kurzu, nie na hostovanú službu Microsoftu. Táto lekcia nepotvrdzuje, ktorú
revíziu MCP používa hostovaný koncový bod Foundry Toolbox, a kurz tento koncový bod
netestoval voči `2026-07-28`. Ukážky tu volajú nástroje Toolbox
prostredníctvom knižníc agentov Microsoftu, takže nevypisujú verziu protokolu.
Skôr než sa spoľahnete na nejaké `2026-07-28` správanie, pozrite si
[dokumentáciu Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
a spustite
[skript na výpis zoznamu z lekcie 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ktorý vypíše verziu dohodnutú vaším nástrojom Toolbox. Sledujte svoj pokrok v časti
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čo sa naučíte

Na konci tejto lekcie budete vedieť:

- Spustiť hostovaného agenta v jazyku Python alebo .NET, ktorý získava nástroje z
  nástroja Toolbox.
- Ukázať, že `require_approval=always` samo osebe nezastaví volanie nástroja, a
  pridať kontrolu schválenia na strane volajúceho, ktorá sa najprv opýta používateľa.
- Pripnúť agenta ku konkrétnej verzii nástroja Toolbox a vysvetliť, ako funguje jej nasadenie.
- Vysvetliť, kedy zapnúť vyhľadávanie nástrojov pre rozsiahly nástroj Toolbox.
- Opísať, ako sa nástroj Toolbox prihlasuje do nadväzujúceho nástroja v mene používateľa.

## Toolkit, Toolbox a mostík sú rôzne veci

**Foundry Toolkit** je rozšírenie pre VS Code, ktoré dokáže vygenerovať úvodný kód pre
nástroj Toolbox. **Foundry Toolbox** je spravovaný koncový bod MCP používaný v tejto lekcii. Nástroj
**mostík MCP** v [lekcii 5.13](../mcp-foundry-agent-integration/README.md) je
vzor z kurzu, v ktorom vlastný kód odovzdáva nástroje MCP agentovi. Pozrite si
[porovnávaciu tabuľku](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
a položky v slovníku pre
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) a
[mostík MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Ako ukážka do seba zapadá

Každá ukážka má dva programy:

- A **hostovaného agenta** ktorý poskytuje protokol Responses na
  `http://localhost:8088`. K vášmu nástroju Toolbox sa pripája cez MCP pomocou
  tokenu Microsoft Entra a umožňuje modelu vyberať nástroje.
- Malého **volajúceho** ktorý odošle agentovi otázku. Keď chce agent
  spustiť nástroj vyžadujúci schválenie, volajúci zobrazí názov nástroja a
  argumenty a opýta sa vás `y/N` ešte pred spustením čohokoľvek.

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

*Textový opis:* položíte volajúcemu otázku a ten ju odošle
hostovanému agentovi. Agent vypíše nástroje nástroja Toolbox. Keď model vyberie
nástroj vyžadujúci schválenie, agent namiesto jeho zavolania vráti žiadosť o
schválenie. Volajúci vám zobrazí názov nástroja a argumenty a požiada vás o `y`.
odpoveď. Odošle ju späť v rámci tej istej konverzácie. Agent zavolá nástroj
iba vtedy, ak ste ho schválili; v opačnom prípade odpovie bez použitia nástroja.

| Jazyk | Hostovaný agent | Volajúci | Kontrola schválenia |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Pokyny na nastavenie a spustenie nájdete v súbore [README pre Python](python/README.md) a v súbore
[README pre .NET](dotnet/README.md).

## Schválenie je vašou zodpovednosťou

V nástroji Toolbox môžete nástroj označiť ako `require_approval=always`
([Konfigurovať require_approval pri nástroji](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Toto nastavenie predstavuje **metadáta**. Koncový bod MCP nástroja Toolbox **neblokuje**
`tools/call` volanie daného nástroja, takže agent ho môže stále zavolať bez toho, aby sa niekoho
opýtal. Ani veta v systémovej výzve, napríklad „vždy sa najprv opýtaj“,
nič nevynucuje. Kód spúšťajúci agenta musí pozastaviť jeho činnosť, opýtať sa
používateľa a pokračovať až po kladnej odpovedi. Pozrite si časť
[Vynútenie schválenia nástroja](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Rámce agentov pomáhajú, ale samotnú kontrolu nevykonávajú:

- V jazyku Python `FoundryToolbox` číta `require_approval` metadáta nástroja
  keď nenastavíte `approval_mode`; volanie tohto nástroja potom zmení na
  `mcp_approval_request`.
- V jazyku .NET `AddFoundryToolboxes` obalí `always` nástroje tak, aby vytvorili
  žiadosť o schválenie namiesto ich spustenia.

Oba prístupy iba **vytvoria** žiadosť. Niekto ju ešte musí zobraziť používateľovi
a odoslať odpoveď. V týchto ukážkach to robí volajúci a rozhodnutie
prijíma jedna malá funkcia, ktorú môžete otestovať:

- Schváli iba vtedy, keď zadáte `y` alebo `yes`.
- Všetko ostatné **zamietne** vrátane prázdneho riadka.
- Žiadosť **zamietne** aj vtedy, keď nie je nikoho, koho by sa mohla opýtať (napríklad keď je vstup presmerovaný alebo keď sa
  program spúšťa v CI).
- Žiadosť **zamietne** aj vtedy, keď ju nedostala, prípadne keď chýba názov nástroja alebo
  argumenty nie sú objekt JSON.
- Odpoveď odošle ako `mcp_approval_response` s príslušným
  `approval_request_id`v rámci tej istej konverzácie (`previous_response_id`).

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

.NET (`ApprovalGate.cs`) postupuje podľa rovnakých pravidiel v `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Nevypínajte ukladanie odpovedí.** Hostovaný agent uchováva každú čakajúcu žiadosť o schválenie,
> aby ju mohol priradiť k vašej odpovedi. Ak volajúci odošle
> `"store": false`, hostiteľ Pythonu tento stav neuloží a vašu
> `mcp_approval_response` nebude možné priradiť. Ukážky nikdy nenastavujú `store`.

Learn odporúča používať `require_approval: never` ak vaše prostredie nedokáže pozastaviť činnosť,
zhromaždiť odpoveď a pokračovať. Tieto ukážky to dokážu, preto zachovávajú
`always`. Porovnajte to s ďalšími materiálmi kurzu o schvaľovaní:

- Pokyny na schvaľovanie v časti [Pridanie LLM do klienta](../../03-GettingStarted/03-llm-client/README.md).
- Typované schválenie v`yes` lekcii 5.13 [Schválenie je zodpovednosťou vášho agenta](../mcp-foundry-agent-integration/README.md).
- [v lekcii 3.16.](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  Modul
- zabezpečenia [Pripnutie verzie nástroja Toolbox](../../02-Security/README.md).

## Každá zmena nástroja Toolbox vytvorí novú, nemennú

verziu **Správa verzií nástroja Toolbox**
([Prvá verzia sa stane](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
nástroja Toolbox. Neskoršie verzie sa k agentom `default_version`nedostanú, kým jednu
nepovýšite na predvolenú
[Nástroj Toolbox má dva koncové body](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Získanie koncového bodu MCP nástroja Toolbox
([Rola](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Koncový bod | Správanie | Spotrebiteľ |
| --- | --- | --- |
| Vždy poskytuje aktuálnu | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Vývojár `default_version` |
| Poskytuje presne túto verziu | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Vyberte si možnosť, ktorá vám vyhovuje |

Používajte predvolený
([koncový bod spotrebiteľa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **. Povýšením novej verzie sa zmenia** (nástroje vášho agenta bez opätovného nasadenia. Obe ukážky to takto robia predvolene.)Pripnite konkrétnu verziu
  vývojársky koncový bod
- **. Agent si zachová rovnaké nástroje** (dovtedy, kým nezmeníte jeho konfiguráciu. Použite tento postup na otestovanie verzie pred jej)povýšením alebo na postupné zavádzanie zmien v jednotlivých agentoch.
  V ukážke Pythonu pripnite verziu nastavením
  na

vývojársky koncový bod; má prednosť pred `TOOLBOX_ENDPOINT` . Ukážka .NET
používa `TOOLBOX_NAME`s názvom nástroja Toolbox, ktorý sa pripája ku koncovému bodu spotrebiteľa
a sleduje predvolenú verziu. `AddFoundryToolboxes` Vyhľadávanie nástrojov vo veľkom nástroji Toolbox
Keď nástroj Toolbox obsahuje veľa nástrojov, odosielanie všetkých ich opisov modelu

## plytvá kontextom a zvyšuje pravdepodobnosť nesprávneho výberu.

Vyhľadávanie nástrojov
tento problém rieši. Pridajte do nástroja Toolbox
[alebo vyberte možnosť](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
Vyhľadávanie `{"type": "toolbox_search"}` nástrojov **vo Foundry Toolkit. Potom
skryje nástroje nástroja Toolbox a** namiesto nich vráti dva pomocné nástroje `tools/list` Ako funguje vyhľadávanie nástrojov
prijíma prirodzenojazyčný
([a voliteľný](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` predvolene 5, najviac 10 `query` a vracia definície najvhodnejších nástrojov, `limit`
  (zoradené pomocou BM25.) spúšťa nájdený nástroj podľa názvu.
  Learn odporúča vyhľadávanie nástrojov, keď má nástroj Toolbox viac než 10 – 15 nástrojov. Ak chcete
- `call_tool` uľahčiť vyhľadanie dôležitých nástrojov, nastavte

alebo
pri nástroji `pin` Spresnenie vyhľadávania nástrojov `additional_search_text` Schvaľovanie sa stále uplatňuje: kontrola volajúceho zobrazuje
([skutočný](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

názov nástroja a **argumenty v žiadosti o schválenie, preto si ich pred schválením pozorne prečítajte. Ukážky na použitie vyhľadávania nástrojov nevyžadujú zmeny kódu.** Prihlásenie v mene používateľa
Váš agent sa vždy prihlasuje do nástroja Toolbox pomocou vlastnej identity Entra
`call_tool` vaše

## poverenie vývojára pri lokálnom spustení

. Niektoré nadväzujúce nástroje tiež potrebujú (vedieť
ktorý používateľ)odosiela požiadavku, napríklad aby mohli čítať iba jeho poštu alebo
súbory. Toto nastavíte v **pripojení projektu** nástroja, nie v kóde
agenta **Konfigurácia delegovania používateľa Microsoft Entra**, Vyberte typ overenia pre pripojenie
Výber typu overenia ([Typ overenia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Kto koná
([Poznámky](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Foundry alebo identita agenta v mene používateľa | Používa kontext používateľa z prichádzajúcej požiadavky agenta | Preview |
| --- | --- | --- |
| `UserEntraToken` | Identita agenta v mene používateľa | Vyžaduje schému |
| `AgentOnBehalfOfUser` (**koncového bodu**) | Používateľ sa počas konverzácie prihlási do nástroja | Používateľ udelí súhlas OAuth v samostatnom kroku `AgentBlueprint` Textový opis |
| `OAuth2` | používateľ sa prihlási do klientskej aplikácie, ktorá odošle | požiadavku hostovanému agentovi. Agent zavolá nástroj Toolbox s vlastným tokenom a |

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

*identifikátorom volania požiadavky. Nástroj Toolbox vyhľadá pripojenie nástroja, získa:* delegovaný token daného používateľa a zavolá nadväzujúci nástroj. Nástroj vráti
iba údaje, ktoré daný používateľ smie vidieť.
Majte na pamäti tieto pravidlá:
Integrácie hostovaného agenta odovzdávajú nástroju Toolbox identifikátor volania požiadavky
za vás

do

- hlavičky
  . Nikdy ho nezapisujte napevno ani ho opätovne nepoužívajte (z inej požiadavky. `x-agent-foundry-call-id` Nástroje OpenAPI nepodporujú prenášanie identity OAuth)ani v nástroji Toolbox. Použite anonymné overenie, overenie pomocou kľúča alebo spravovanú identitu.
  Otestujte prístup dvoch rôznych používateľov a potvrďte, že každý vidí iba svoje vlastné údaje.
- [Nezapisujte tokeny ani odkazy na udelenie súhlasu do protokolov.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  Vysvetlenie pojmov nájdete v časti
  Možnosti delegovania používateľa
- a
  Pripojenie agenta k nástroju Toolbox

Funkcie vo verzii Preview
[Tieto funkcie nástroja Toolbox sú vo verzii](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Preview
[. Môžu sa zmeniť a nemusia byť](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## dostupné vo všetkých oblastiach:

Build a hosted agent with Foundry Toolbox **Preview**. They can change, and they might not
be available in every region:

- **Zručnosti** (**Ukážka**):
  [Zručnosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Spravované konektory** (**Ukážka**): spravované servery MCP využívajúce
  [menné priestory konektorov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Dlhodobé úlohy** (**Ukážka**):
  [Dlhodobé operácie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn prepája túto funkciu so špecifikáciou MCP `2025-11-25`. Tento kurz
  nebol testovaný v kombinácii s `2026-07-28`; pozrite si
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentifikácia (**Ukážka**): pozrite si
  [Prihlásenie v mene používateľa](#sign-in-on-the-users-behalf).

Ukážky nezávisia od žiadnej funkcie vo verzii Preview.

## Spustenie ukážok

1. Vytvorte alebo znova použite toolbox aspoň s jedným nástrojom. Ak chcete zistiť, či kontrola schválenia
   funguje, označte jeden nástroj `require_approval=always`. Postupujte podľa pokynov v
   [Získanie koncového bodu toolboxu](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   v lekcii 3.16.
2. Podľa pokynov v súbore [README pre Python](python/README.md) alebo v súbore
   [README pre .NET](dotnet/README.md) nastavte `.env`, spustite agenta a spustite
   volajúcu aplikáciu.
3. Položte otázku, ktorá vyžaduje nástroj schválenia. Najprv odpovedzte `n` a potvrďte, že sa nástroj
   nespustí. Potom sa opýtajte znova a odpovedzte `y`.
4. Spustite offline testy. Kontrolujú pravidlá schvaľovania bez Azure.

## Iné jazyky

Spoločnosť Microsoft spravuje integrácie toolboxu iba pre **Python a .NET** , preto táto
lekcia neobsahuje ukážky pre TypeScript, Java ani Rust. Iný jazyk
by vyžadoval obyčajného klienta MCP Streamable HTTP, vlastné prihlásenie Entra pre
`https://ai.azure.com/.default`a vlastnú implementáciu zmluvy
runtime hostovaného agenta
([Použite toolbox s hostovaným agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Ukážky pre iné jazyky sú naplánované. Čakajú na testovanie v kombinácii so
špecifikáciou MCP `2026-07-28`; priebeh sledujte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po dokončení vykonajte vyčistenie

Odstráňte vytvorené prostriedky, aby ste za ne ďalej neplatili. Použite nástroj
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` verzie 1.25 alebo novšej s `microsoft.foundry` rozšírením):

1. Zastavte lokálneho agenta (Ctrl+C) a odstráňte svoj súbor `.env`
   . Ak ste spustili hostiteľa Python, môžete odstrániť aj jeho lokálny priečinok so stavom
   (`~/.agentserver/state_stores`, prípadne priečinok v `AGENTSERVER_STATE_ROOT`).
2. Odstráňte toolbox. Jeho koncový bod potom prestane fungovať:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ak je toolbox deklarovaný v súbore `azure.yaml`, `azd deploy --all`
   vytvorí ho znova; odstráňte ho aj z `azure.yaml` .
3. Odstráňte všetky pripojenia, ktoré ste vytvorili iba pre túto lekciu:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ak ste `azd` vytvorili projekt Foundry pre túto lekciu, spustite `azd down` z
   tohto priečinka. Natrvalo sa tým odstráni skupina prostriedkov projektu aj
   všetko v nej, preto tento príkaz nespúšťajte v zdieľanom projekte. Ak ste vybrali
   existujúci **projekt,** , `azd down` projekt, jeho skupina prostriedkov
   aj všetci nasadení hostovaní agenti zostanú zachovaní; nepotrebné prostriedky odstráňte
   samostatne (napríklad na portáli Foundry).
5. Ak ste vytvorili skupinu prostriedkov iba pre túto lekciu, môžete ju odstrániť na
   portáli Azure.

Pozrite si tému [Vyčistenie prostriedkov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Riešenie problémov

| Príznak | Čo skontrolovať |
| --- | --- |
| Agent sa ukončí s chybou chýbajúceho nastavenia | Skopírujte `.env.example` do `.env` a vyplňte všetky hodnoty. |
| Odpoveď HTTP 401 alebo 403 z toolboxu | Prihláste sa znova pomocou `az login`a skontrolujte svoju rolu v projekte. Pozrite si tému [Autentifikácia agenta v toolboxe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent sa spustí, ale nemá žiadne nástroje | Skontrolujte `TOOLBOX_NAME` a overte, či predvolená verzia obsahuje nástroje. Pozrite si tému [Riešenie problémov s pripojením](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nezobrazí sa výzva na schválenie | Nástroj nie je označený ako `require_approval=always` vo verzii, ktorú používa agent. Skontrolujte verziu alebo ju pripnite. |
| Odpoveď na schválenie sa odmietne | Volajúca aplikácia odoslala odpoveď v novej konverzácii alebo bolo úložisko vypnuté. Odošlite ju pomocou `previous_response_id` a nenastavujte `store` na `false`. |
| Volajúca aplikácia zamietne bez opýtania | Vstup nie je interaktívny (presmerovaný alebo v CI). Spustite volajúcu aplikáciu v termináli. |
| Čokoľvek iné | Pozrite si [riešenie problémov v lekcii 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) a [Riešenie problémov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Do žiadostí o podporu nikdy nevkladajte tokeny. |

## Overte si, čo ste sa naučili

1. Nástroj je označený ako `require_approval=always`. Čo zabráni neschválenému volaniu?
   *Váš kód: volajúca aplikácia sa opýta používateľa a schváli to iba pri výslovnom súhlase.
   Koncový bod toolboxu volanie neblokuje.*
2. Volajúca aplikácia beží v CI bez terminálu. Čo má urobiť kontrola schválenia?
   *Zamietnuť volanie.*
3. Vytvorili ste verziu 3 toolboxu, ale agenti stále používajú verziu 2. Prečo?
   *Verzia 3 nie je nastavená ako predvolená. Nastavte ju ako predvolenú alebo pripnite agentov k
   vývojovému koncovému bodu verzie 3.*
4. Kedy by ste mali zapnúť vyhľadávanie nástrojov? *Keď má toolbox veľa nástrojov (Dokumentácia
   odporúča viac než 10–15).*

## Zhrnutie a ďalší krok

Spustili ste hostovaného agenta, ktorý získava nástroje z toolboxu Foundry, a
do vlastného kódu ste pridali kontrolu schválenia, pretože toolbox ju nevynucuje
`require_approval`. Ukázali ste si aj pripnutie verzií, vyhľadávanie vo veľkých toolboxoch
a prihlásenie v mene používateľa. Nezabudnite [vyčistiť prostriedky](#clean-up-when-you-finish),
a potom sa vráťte na [prehľad rozšírených tém](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->