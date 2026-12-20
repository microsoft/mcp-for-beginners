# Ustvarite gostujočega agenta z orodjem Foundry Toolbox

**Neobvezno – potrebujete oblak.** Ta lekcija ni del brezplačne začetne učne poti.

**5. stopnja · Napredno · Neobvezno.** **Ocenjeni čas:** 60–90 minut,
brez vzpostavitve virov v oblaku. **Predpogoj:**
[Kaj je Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lekcija 3.16) in
[Integracija MCP z agenti Foundry](../mcp-foundry-agent-integration/README.md)
(lekcija 5.13).

> [!WARNING]
> **Potrebujete plačljive (vire Azure).** Potrebujete naročnino Azure,
> [projekt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> z orodjem Toolbox in uvedenim modelom. Ti viri lahko povzročajo stroške,
> dokler obstajajo. Če sledite brezplačni začetni učni poti, preskočite to lekcijo;
> nobena poznejša lekcija v tečaju ni odvisna od nje. Ko končate, sledite navodilom
> [Po koncu počistite vire](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Omejitev gostovane končne točke:** Ta ciljna različica velja za lokalno kodo in
orodja v tem tečaju, ne pa za Microsoftovo gostovano storitev. V tej lekciji ne potrjujemo, katero revizijo MCP uporablja gostovana končna točka Foundry Toolbox, prav tako tečaj te
končne točke ni
preizkusil glede na `2026-07-28`. Vzorci tukaj kličejo orodje Toolbox
prek Microsoftovih agentnih knjižnic, zato ne izpišejo različice protokola.
Preden se zanesete na katero koli `2026-07-28` vedenje, preverite
[dokumentacijo Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
in zaženite
[skript za izpis seznama iz lekcije 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ki izpiše različico, o kateri se dogovori vaše orodje Toolbox. Napredek spremljajte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Kaj se boste naučili

Ob koncu te lekcije boste znali:

- Zagnati gostujočega agenta v Pythonu ali .NET, ki pridobiva orodja iz orodja
  Toolbox.
- Pokazati, da `require_approval=always` sama po sebi ne prepreči klica orodja, in
  dodati preverjanje odobritve na strani klicatelja, ki najprej vpraša uporabnika.
- Zakleniti agenta na eno različico orodja Toolbox in pojasniti, kako poteka nadgradnja.
- Pojasniti, kdaj v velikem orodju Toolbox vključiti iskanje orodij.
- Opisati, kako se orodje Toolbox v imenu uporabnika prijavi v nadaljnje orodje.

## Toolkit, Toolbox in most so različne stvari

**Foundry Toolkit** je razširitev za VS Code, ki lahko ustvari začetno kodo za
orodje Toolbox. **Foundry Toolbox** je upravljana končna točka MCP, ki jo uporablja ta lekcija.
**Most MCP** iz [lekcije 5.13](../mcp-foundry-agent-integration/README.md) je
vzorec iz tečaja, pri katerem vaša koda agentu posreduje orodja MCP. Oglejte si
[primerjalno tabelo](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
in vnose v slovarju za
[Foundry Toolkit,](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) in
[most MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Kako se vzorec sestavi

Vsak vzorec ima dva programa:

- A **gostujoči agent,** ki streže protokol Responses na
  `http://localhost:8088`. Z vašim orodjem Toolbox se poveže prek MCP z žetonom
  Microsoft Entra in modelu omogoča izbiro orodij.
- Majhen **klicatelj,** ki agentu pošlje vprašanje. Ko želi agent zagnati
  orodje, ki zahteva odobritev, klicatelj prikaže ime orodja in
  argumente ter vas vpraša, `y/N` preden se karkoli zažene.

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

*Besedilni opis:* vi klicatelju zastavite vprašanje, klicatelj pa ga pošlje
gostujočemu agentu. Agent prikaže seznam orodij orodja Toolbox. Ko model izbere
orodje, ki zahteva odobritev, agent namesto klica vrne zahtevo za odobritev.
Klicatelj vam prikaže ime orodja in argumente ter vas prosi za odgovor. `y`.
Vaš odgovor pošlje nazaj v isti pogovor. Agent pokliče orodje
samo, če ste ga odobrili; sicer odgovori brez uporabe orodja.

| Jezik | Gostujoči agent | Klicatelj | Preverjanje odobritve |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Navodila za nastavitev in zagon so v datotekah [README za Python](python/README.md) in
[README za .NET](dotnet/README.md).

## Odobritev mora zagotoviti vaša koda

V orodju Toolbox lahko orodje označite kot `require_approval=always`
([Konfiguriraj require_approval za orodje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Ta nastavitev je **metapodatek**. Končna točka MCP orodja Toolbox **ne blokira**
`tools/call` klica tega orodja, zato ga agent še vedno lahko pokliče, ne da bi koga
vprašal. Tudi stavek v sistemskem pozivu, kot je »vedno najprej vprašaj«,
ničesar ne zagotavlja. Koda, ki zažene agenta, se mora ustaviti, vprašati
uporabnika in nadaljevati šele po pritrdilnem odgovoru. Oglejte si
[Uveljavljanje odobritve orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Ogrodja agentov so v pomoč, vendar ne izvajajo preverjanja:

- V Pythonu `FoundryToolbox` prebere `require_approval` metapodatke
  orodja, kadar ne nastavite `approval_mode`, in klic tega orodja spremeni v
  `mcp_approval_request`.
- V .NET `AddFoundryToolboxes` ovije `always` orodja, tako da ustvarijo
  zahtevo za odobritev, namesto da bi se zagnala.

Oba zgolj **ustvarita** zahtevo. Nekdo jo mora še vedno prikazati osebi
in poslati odgovor nazaj. V teh vzorcih to stori klicatelj, odločitev pa
sprejme ena majhna funkcija, ki jo lahko preizkusite:

- Odobri samo, če vnesete `y` ali `yes`.
- Vse drugo **zavrne,** tudi prazno vrstico.
- Zavrne **vse** kadar ni nikogar, ki bi ga lahko vprašal (na primer, če je vhod preusmerjen ali se
  program izvaja v CI).
- Zavrne **zahtevo, ki je ni prejel, ali zahtevo brez imena orodja oziroma z** argumenti, ki niso objekt JSON.
  Odgovor pošlje kot
- z ustreznim `mcp_approval_response` v istem pogovoru
  `approval_request_id`Python (`previous_response_id`).

, skrajšana različica; polna različica izpiše tudi razlog zavrnitve (`approval.py`razlog):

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

.NET (`ApprovalGate.cs`) upošteva enaka pravila v `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Ne izklopite shranjevanja odgovorov.** Gostujoči agent ohrani vsako čakajočo zahtevo za odobritev, da lahko vaš odgovor poveže z njo. Če klicatelj pošlje
> , gostitelj Python tega stanja ne shrani, zato vašega
> `"store": false`odgovora
> `mcp_approval_response` ni mogoče povezati. Vzorci nikoli ne nastavijo `store`.

Learn priporoča uporabo `require_approval: never` razen če se lahko vaše izvajalno okolje ustavi,
zbere odgovor in nadaljuje. Ti vzorci to zmorejo, zato ohranijo
`always`. Primerjajte to z drugim gradivom tečaja o odobritvah:

- Navodila za odobritve v lekciji [Dodajanje LLM-ja odjemalcu](../../03-GettingStarted/03-llm-client/README.md).
- Tipizirana`yes` odobritev v [lekciji 5.13](../mcp-foundry-agent-integration/README.md).
- [Odobritev je naloga vašega agenta](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  v lekciji 3.16.
- Varnostni [modul](../../02-Security/README.md).

## Zaklenite različico orodja Toolbox

Vsaka sprememba orodja Toolbox ustvari novo, nespremenljivo **različico**
([Upravljanje različic orodja Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Prva različica postane `default_version`orodja Toolbox. Poznejše različice ne dosežejo
agentov, dokler ene ne
[promovirate v privzeto](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Orodje Toolbox ima dve končni točki
([Pridobivanje končne točke MCP orodja Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Vloga | Končna točka | Delovanje |
| --- | --- | --- |
| Uporabnik | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Vedno streže trenutno `default_version` |
| Razvijalec | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Streže točno določeno različico |

Izberite ustrezno možnost
([Izberite končno točko orodja Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Sledite privzeti različici** (uporabniško končno točko). Promocija nove različice spremeni
  orodja vašega agenta brez ponovne uvedbe. Oba vzorca to privzeto počneta.
- **Zaklenite različico** (razvojno končno točko). Agent ohrani ista orodja,
  dokler ne spremenite njegove konfiguracije. To uporabite za preizkus različice, preden jo
  promovirate, ali za postopno uvajanje sprememb, po enem agentu naenkrat.

V vzorcu za Python zaklenete različico tako, da nastavite `TOOLBOX_ENDPOINT` na
razvojno končno točko; ta ima prednost pred `TOOLBOX_NAME`. Vzorec za .NET
uporablja `AddFoundryToolboxes` z imenom orodja Toolbox, kar vzpostavi povezavo z uporabniško
končno točko in sledi privzeti različici.

## Iskanje orodij v velikem orodju Toolbox

Ko orodje Toolbox vsebuje veliko orodij, pošiljanje vseh njihovih opisov modelu
po nepotrebnem porablja kontekst in poveča verjetnost napačne izbire.
[Iskanje orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
to odpravi. V orodje Toolbox dodajte `{"type": "toolbox_search"}` ali pa v Foundry Toolkit izberite možnost **Iskanje
orodij. Nato** skrije orodja orodja Toolbox in `tools/list` namesto njih ponudi dve pomožni orodji
ki omogočata iskanje
([Kako deluje iskanje orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` sprejme besedilo v naravnem jeziku `query` in neobvezni parameter `limit`
  (privzeto 5, največ 10) ter vrne definicije najprimernejših orodij,
  razvrščene z BM25.
- `call_tool` zažene odkrito orodje po imenu.

Learn priporoča iskanje orodij, kadar ima orodje Toolbox več kot 10–15 orodij. Da bodo pomembna orodja lažje najdljiva, nastavite
ali `pin` za orodje `additional_search_text` Natančnejše odkrivanje orodij
([Odobritev še vedno velja: preverjanje klicatelja vidi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

pravo **ime orodja in** argumente v zahtevi za odobritev, zato jih pred odobritvijo natančno preberite.
Za uporabo iskanja orodij v vzorcih niso potrebne spremembe kode.
`call_tool` Zahteva

## Prijava v imenu uporabnika

Vaš agent se v orodje Toolbox vedno prijavi z lastno identiteto Entra (s svojimi
poverilnicami razvijalca pri lokalnem zagonu). Nekatera nadaljnja orodja morajo tudi
vedeti, **kateri uporabnik** pošilja zahtevo, na primer da lahko bere samo pošto ali
datoteke tega uporabnika. To nastavite v **povezavi projekta**, za orodje, ne pa v
kodi agenta ([Konfiguriranje delegiranja uporabnikov Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Izberite vrsto preverjanja pristnosti za povezavo
([Izbira vrste preverjanja pristnosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Vrsta preverjanja pristnosti | Kdo deluje | Opombe |
| --- | --- | --- |
| `UserEntraToken` | Foundry ali identiteta agenta v imenu uporabnika | Uporabi uporabnikov kontekst iz dohodne zahteve agenta |
| `AgentOnBehalfOfUser` (**Predogled**) | Identiteta agenta v imenu uporabnika | Zahteva shemo končne točke `AgentBlueprint` endpoint |
| `OAuth2` | Uporabnik se med pogovorom prijavi v orodje | Uporabnik opravi ločeno odobritev OAuth |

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

*Besedilni opis:* uporabnik se prijavi v odjemalsko aplikacijo, ki pošlje
zahtevo gostujočemu agentu. Agent pokliče orodje Toolbox z lastnim žetonom in
ID-jem klica iz zahteve. Orodje Toolbox poišče povezavo orodja, pridobi
delegirani žeton za tega uporabnika in pokliče nadaljnje orodje. Orodje vrne
samo podatke, ki jih ta uporabnik sme videti.

Upoštevajte ta pravila:

- Integracije gostujočega agenta posredujejo ID klica iz zahteve orodju Toolbox namesto
  vas (v `x-agent-foundry-call-id` glavi). Nikoli ga ne zapišite neposredno v kodo in ga ne uporabite znova
  iz druge zahteve.
- [Orodja OpenAPI ne podpirajo posredovanja identitete OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  niti v orodju Toolbox. Zanje uporabite anonimno preverjanje pristnosti, preverjanje pristnosti s ključem ali upravljano identiteto.
  Preizkusite z dvema različnima uporabnikoma in potrdite, da vsak vidi samo svoje podatke.
- Ne beležite žetonov ali povezav za privolitev.
  Za razlago pojmov glejte

Možnosti delegiranja uporabnikov
[in](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Povezovanje agenta z orodjem Toolbox
[funkcije v predogledu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Funkcije v predogledu

Te funkcije orodja Toolbox so v **predogledu**. . Lahko se spremenijo in morda niso
na voljo v vseh regijah:

- **Veščine** (**Predogled**):
  [Veščine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Upravljani povezovalniki** (**Predogled**): upravljani strežniki MCP, ki jih poganjajo
  [imenska območja povezovalnikov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Dolgotrajna opravila** (**Predogled**):
  [Dolgotrajne operacije](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn to funkcijo povezuje s specifikacijo MCP `2025-11-25`. Ta tečaj
  je ni preizkusil v povezavi s `2026-07-28`; glejte
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** preverjanje pristnosti (**Predogled**): glejte
  [Vpis v imenu uporabnika](#sign-in-on-the-users-behalf).

Vzorci niso odvisni od nobene funkcije v predogledu.

## Zagon vzorcev

1. Ustvarite zbirko orodij ali uporabite obstoječo, ki vsebuje vsaj eno orodje. Če želite preveriti, ali preverjanje odobritve
   deluje, označite eno orodje `require_approval=always`. Upoštevajte navodila v
   [Pridobite končno točko zbirke orodij](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   v lekciji 3.16.
2. Upoštevajte navodila v [datoteki README za Python](python/README.md) ali
   [datoteki README za .NET](dotnet/README.md) za nastavitev `.env`, zagon agenta in izvajanje
   klicatelja.
3. Zastavite vprašanje, pri katerem je potrebno orodje za odobritev. Najprej odgovorite `n` in potrdite, da se
   orodje ne zažene. Nato vprašanje zastavite znova in odgovorite `y`.
4. Zaženite preskuse brez povezave. Preverijo pravila odobritve brez uporabe Azure.

## Drugi jeziki

Microsoft vzdržuje integracije zbirke orodij samo za **Python in .NET** , zato ta
lekcija ne vključuje vzorcev za TypeScript, Java ali Rust. Za drug jezik
bi potrebovali navadnega odjemalca MCP Streamable HTTP, lastno prijavo Entra za
`https://ai.azure.com/.default`in lastno implementacijo pogodbe izvajalnega okolja
gostujočega agenta
([Uporabite zbirko orodij z gostujočim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Vzorci za druge jezike so načrtovani. Čakajo na preizkušanje glede na
specifikacijo MCP `2026-07-28`; spremljajte napredek v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po koncu počistite

Izbrišite ustvarjene vire, da zanje ne boste več plačevali. Uporabite
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` različice 1.25 ali novejše z `microsoft.foundry` razširitvijo):

1. Ustavite lokalnega agenta (Ctrl+C) in izbrišite njegovo `.env`
   datoteko. Če ste zagnali gostitelja Python, lahko izbrišete tudi njegovo lokalno mapo s stanjem
   (`~/.agentserver/state_stores`ali mapo v `AGENTSERVER_STATE_ROOT`).
2. Izbrišite zbirko orodij. Njena končna točka po tem ne bo več delovala:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Če je zbirka orodij navedena v vaši `azure.yaml`, `azd deploy --all`
   jo znova ustvari; odstranite jo tudi iz `azure.yaml` .
3. Izbrišite vse povezave, ki ste jih ustvarili samo za to lekcijo:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Če ste `azd` za to lekcijo ustvarili projekt Foundry, zaženite `azd down` iz
   te mape. S tem trajno izbrišete skupino virov projekta in
   vse, kar je v njej, zato ukaza ne zaženite za projekt v skupni rabi. Če ste izbrali
   obstoječi **obstoječi** projekt, `azd down` projekt, njegovo skupino virov
   in vse uvedene gostujoče agente pusti nedotaknjene; tiste, ki jih ne potrebujete več, izbrišite
   ločeno (na primer na portalu Foundry).
5. Če ste skupino virov ustvarili samo za to lekcijo, jo lahko izbrišete tudi na
   portalu Azure.

Glejte [Čiščenje virov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Odpravljanje težav

| Simptom | Kaj preveriti |
| --- | --- |
| Agent se zapre z napako o manjkajoči nastavitvi | Kopirajte `.env.example` v `.env` in izpolnite vse vrednosti. |
| HTTP 401 ali 403 iz zbirke orodij | Znova se vpišite z `az login`in preverite svojo vlogo v projektu. Glejte [Preverjanje pristnosti agenta za zbirko orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent se zažene, vendar nima orodij | Preverite `TOOLBOX_NAME` in se prepričajte, da ima privzeta različica orodja. Glejte [Odpravljanje težav s povezavo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Poziv za odobritev se ne prikaže | Orodje v različici, ki jo uporablja agent, ni označeno kot `require_approval=always` . Preverite različico ali jo določite izrecno. |
| Odgovor za odobritev je zavrnjen | Klicatelj je odgovor poslal v novem pogovoru ali pa je bilo shranjevanje izklopljeno. Pošljite ga z `previous_response_id` in ne nastavite `store` na `false`. |
| Klicatelj zavrne, ne da bi vprašal | Vnos ni interaktiven (preusmerjen ali CI). Klicatelja zaženite v terminalu. |
| Kaj drugega | Glejte [odpravljanje težav v lekciji 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) in [Odpravljanje težav](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). V zahtevkih za podporo nikoli ne vključujte žetonov. |

## Preverite svoje razumevanje

1. Orodje je označeno kot `require_approval=always`. Kaj prepreči neodobren klic?
   *Vaša koda: klicatelj vpraša uporabnika in odobritev poda samo ob izrecnem pritrdilnem odgovoru.
   Končna točka zbirke orodij klica ne blokira.*
2. Vaš klicatelj se izvaja v CI brez terminala. Kaj naj stori preverjanje odobritve?
   *Zavrne klic.*
3. Ustvarili ste različico 3 zbirke orodij, vendar agenti še vedno uporabljajo različico 2. Zakaj?
   *Različica 3 ni nastavljena kot privzeta. Nastavite jo kot privzeto ali agente pripnite na
   razvojno končno točko različice 3.*
4. Kdaj naj vklopite iskanje orodij? *Ko ima zbirka orodij veliko orodij (Learn
   priporoča več kot 10–15).*

## Povzetek in naslednji korak

Zagnali ste gostujočega agenta, ki orodja pridobiva iz zbirke orodij Foundry, in
v svojo kodo dodali preverjanje odobritve, ker ga zbirka orodij ne uveljavlja
`require_approval`. Videli ste tudi, kako pripeti različice, iskati po velikih zbirkah orodij,
in se vpisati v imenu uporabnika. Ne pozabite [počistiti](#clean-up-when-you-finish),
in se nato vrniti na [pregled naprednih tem](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->