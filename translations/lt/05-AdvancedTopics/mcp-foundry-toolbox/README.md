# Sukurkite priglobtą agentą naudodami Foundry Toolbox

**Neprivaloma – reikalingas debesis.** Ši pamoka nepriklauso nemokamam pradedančiųjų kursui.

**5 etapas · Pažengusiesiems · Neprivaloma.** **Numatoma trukmė:** 60–90 minučių,
neįskaitant debesijos išteklių parengimo. **Būtinos žinios:**
[Kas yra Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(3.16 pamoka) ir
[Integruokite MCP su Foundry agentais](../mcp-foundry-agent-integration/README.md)
(5.13 pamoka).

> [!WARNING]
> **Reikalingi mokami (Azure ištekliai).** Jums reikės Azure prenumeratos,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekto su įrankių rinkiniu ir įdiegto modelio. Šie ištekliai gali kainuoti,
> kol jie egzistuoja. Jei mokotės pagal nemokamą pradedančiųjų kursą, šią
> pamoką praleiskite; nuo jos nepriklauso jokia vėlesnė kurso dalis. Baigę atlikite
> [Išvalykite išteklius baigę](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Pastaba apie priglobtąjį galinį punktą:** Ši specifikacija taikoma vietiniam šio kurso kodui ir
įrankiams, bet ne „Microsoft“ priglobtajai paslaugai. Šioje pamokoje netvirtinama, kurią MCP
versiją naudoja priglobtasis Foundry Toolbox galinis punktas, ir kurse šis
galinis punktas nebuvo išbandytas su `2026-07-28`. Pavyzdžiuose įrankių rinkinys iškviečiamas
naudojant „Microsoft“ agentų bibliotekas, todėl protokolo versija neatspausdinama.
Prieš pasikliaudami bet kokia `2026-07-28` elgsena, patikrinkite
[Foundry Toolbox dokumentaciją](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ir paleiskite
[3.16 pamokos sąrašo scenarijų,](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
kuris išspausdina versiją, dėl kurios susitaria jūsų įrankių rinkinys. Pažangą stebėkite
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ko išmoksite

Baigę šią pamoką galėsite:

- Paleisti priglobtą agentą Python arba .NET aplinkoje, kuris įrankius gauna iš Foundry
  įrankių rinkinio.
- Parodyti, kad `require_approval=always` pats savaime nesustabdo įrankio iškvietimo, ir
  pridėti iškvietėjo pusėje atliekamą patvirtinimo patikrą, kuri pirmiausia paklausia naudotojo.
- Priskirti agentą konkrečiai įrankių rinkinio versijai ir paaiškinti, kaip veikia versijų diegimas.
- Paaiškinti, kada dideliam įrankių rinkiniui įjungti įrankių paiešką.
- Apibūdinti, kaip įrankių rinkinys naudotojo vardu autentifikuojasi prie tolesnio įrankio.

## Toolkit, Toolbox ir tiltas – skirtingi dalykai

**Foundry Toolkit** yra „VS Code“ plėtinys, galintis sugeneruoti pradinį
įrankių rinkinio kodą. **Foundry Toolbox** yra šioje pamokoje naudojamas valdomas MCP galinis punktas. O
**MCP tiltas** iš [5.13 pamokos](../mcp-foundry-agent-integration/README.md) yra
kurso šablonas, pagal kurį jūsų kodas perduoda MCP įrankius agentui. Žr.
[palyginimo lentelę](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ir žodyno įrašus apie
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ir
[MCP tiltą](../../00-Introduction/glossary.md#mcp-bridge).

## Kaip veikia pavyzdys

Kiekviename pavyzdyje yra dvi programos:

- A **priglobtas agentas,** teikiantis Responses protokolą per
  `http://localhost:8088`. Jis per MCP jungiasi prie jūsų įrankių rinkinio naudodamas
  „Microsoft Entra“ atpažinimo žetoną ir leidžia modeliui pasirinkti įrankius.
- Nedidelis **iškvietėjas,** kuris agentui pateikia klausimą. Kai agentas nori
  paleisti patvirtinimo reikalaujantį įrankį, iškvietėjas parodo įrankio pavadinimą ir
  argumentus ir jūsų paklausia `y/N` prieš ką nors paleisdamas.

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

*Tekstinis aprašas:* jūs užduodate klausimą iškvietėjui, o jis perduoda jį
priglobtam agentui. Agentas išvardija įrankių rinkinio įrankius. Kai modelis pasirenka
patvirtinimo reikalaujantį įrankį, agentas vietoj jo iškvietimo pateikia
patvirtinimo užklausą. Iškvietėjas parodo įrankio pavadinimą ir argumentus bei paklausia, ar `y`.
sutinkate. Jis grąžina jūsų atsakymą tame pačiame pokalbyje. Agentas iškviečia įrankį
tik jei patvirtinote; kitu atveju atsako nenaudodamas įrankio.

| Kalba | Priglobtas agentas | Iškvietėjas | Patvirtinimo patikra |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Sąrankos ir paleidimo instrukcijas rasite [Python faile README](python/README.md) ir
[.NET faile README](dotnet/README.md).

## Patvirtinimą turi atlikti jūsų kodas

Įrankių rinkinyje galite pažymėti įrankį `require_approval=always`
([Konfigūruoti require_approval kaip įrankio nustatymą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Šis nustatymas yra **metaduomenys**. Įrankių rinkinio MCP galinis punktas **neblokuoja**
`tools/call` šio įrankio, todėl agentas vis tiek gali jį iškviesti nieko
nepaklausęs. Sistemos raginimo sakinys, pavyzdžiui, „visada pirma paklausk“,
taip pat nieko neužtikrina. Agentą vykdantis kodas turi pristabdyti vykdymą, paklausti
naudotojo ir tęsti tik gavęs teigiamą atsakymą. Žr.
[Kaip užtikrinti įrankio patvirtinimą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agentų sistemos padeda, bet pačios patikros neatlieka:

- Python aplinkoje `FoundryToolbox` nuskaito įrankio `require_approval` metaduomenis
  kai nenustatote `approval_mode`, ir tokio įrankio iškvietimą paverčia
  `mcp_approval_request`.
- .NET aplinkoje `AddFoundryToolboxes` apgaubia `always` įrankius taip, kad jie pateiktų
  patvirtinimo užklausą, užuot vykdę įrankį.

Abiem atvejais tik **sukuriama** užklausa. Kažkas vis tiek turi ją parodyti žmogui
ir grąžinti atsakymą. Šiuose pavyzdžiuose tai atlieka iškvietėjas, o sprendimą
priima viena nedidelė funkcija, kurią galite išbandyti:

- Ji patvirtina tik tada, kai įvedate `y` arba `yes`.
- Ji **atmeta** bet kokį kitą atsakymą, įskaitant tuščią eilutę.
- Ji **atmeta** užklausą, kai nėra ko paklausti, (pavyzdžiui, kai įvestis perduodama vamzdynu arba
  programa vykdoma CI aplinkoje).
- Ji **atmeta** negautą užklausą arba užklausą, kurioje nėra įrankio pavadinimo ar
  argumentai nėra JSON objektas.
- Atsakymas siunčiamas kaip `mcp_approval_response` su atitinkamu
  `approval_request_id`tame pačiame pokalbyje (`previous_response_id`).

Python (`approval.py`, sutrumpinta versija; visa versija taip pat išspausdina atmetimo priežastį):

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

.NET (`ApprovalGate.cs`) taiko tas pačias taisykles `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Neišjunkite atsakymų saugojimo.** Priglobtasis agentas išsaugo kiekvieną laukiančią
> patvirtinimo užklausą, kad galėtų susieti jūsų atsakymą su ja. Jei iškvietėjas siunčia
> `"store": false`, Python priegloba šios būsenos neišsaugo, todėl jūsų
> `mcp_approval_response` negalima susieti. Pavyzdžiuose niekada nenustatoma `store`.

Learn rekomenduoja naudoti `require_approval: never` nebent vykdymo aplinka gali pristabdyti,
surinkti atsakymą ir tęsti. Šie pavyzdžiai tai gali, todėl išsaugo
`always`. Palyginkite su kita kurso medžiaga apie patvirtinimą:

- Patvirtinimo rekomendacijos, pateiktos skiltyje [Pridėkite LLM prie savo kliento](../../03-GettingStarted/03-llm-client/README.md).
- Tipizuotas`yes` patvirtinimas [5.13 pamokoje](../mcp-foundry-agent-integration/README.md).
- [Patvirtinimą turi atlikti jūsų agentas](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  3.16 pamokoje.
- Apie [saugos modulį](../../02-Security/README.md).

## Priskirkite įrankių rinkinio versiją

Kiekvienas įrankių rinkinio pakeitimas sukuria naują, nekintamą **versiją**
([Įrankių rinkinio versijų valdymas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Pirmoji versija tampa įrankių rinkinio `default_version`. Vėlesnės versijos agentų nepasiekia, kol jų
nepažymite kaip numatytosios
[versijos](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Įrankių rinkinys turi du galinius punktus
([Gauti įrankių rinkinio MCP galinį punktą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Vaidmuo | Galinis punktas | Veikimas |
| --- | --- | --- |
| Naudotojas | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Visada pateikia dabartinę `default_version` |
| Kūrėjas | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Pateikia būtent tą versiją |

Pasirinkite tinkamą
([Pasirinkite įrankių rinkinio galinį punktą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Naudokite numatytąją versiją** (naudotojo galinį punktą). Naujos versijos pažymėjimas numatytąja pakeičia
  jūsų agento įrankius jo neįdiegiant iš naujo. Pagal numatytuosius nustatymus taip veikia abu pavyzdžiai.
- **Priskirkite versiją** (kūrėjo galinį punktą). Jūsų agento įrankiai nesikeis,
  kol nepakeisite jo konfigūracijos. Naudokite tai versijai išbandyti prieš ją
  paskelbdami arba pakeitimams diegti po vieną agentą.

Python pavyzdyje priskirkite versiją nustatydami `TOOLBOX_ENDPOINT` į
kūrėjo galinį punktą; jis turi pirmenybę prieš `TOOLBOX_NAME`. .NET pavyzdys
naudoja `AddFoundryToolboxes` su įrankių rinkinio pavadinimu; jis prisijungia prie naudotojo
galinio punkto ir naudoja numatytąją versiją.

## Kaip rasti įrankius dideliame įrankių rinkinyje

Kai įrankių rinkinyje yra daug įrankių, visų jų aprašų siuntimas modeliui
eikvoja konteksto langą ir didina netinkamo pasirinkimo tikimybę.
[Įrankių paieška](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
tai išsprendžia. Pridėkite `{"type": "toolbox_search"}` prie įrankių rinkinio arba pasirinkite **Įrankių
paiešką** Foundry Toolkit. Tada `tools/list` paslepia įrankių rinkinio įrankius ir
vietoj jų pateikia du pagalbinius įrankius
([Kaip veikia įrankių paieška](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` priima natūralia kalba pateiktą `query` užklausą ir pasirenkamą `limit`
  (numatytoji reikšmė – 5, didžiausia – 10) ir grąžina geriausiai atitinkančių įrankių aprašus,
  surikiuotus pagal BM25.
- `call_tool` paleidžia rastą įrankį pagal pavadinimą.

Learn rekomenduoja naudoti įrankių paiešką, kai įrankių rinkinyje yra daugiau nei 10–15 įrankių. Kad
svarbius įrankius būtų lengva rasti, nustatykite `pin` arba `additional_search_text` įrankio nustatymą
([Tiksliau suderinkite įrankių paiešką](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Patvirtinimas vis tiek taikomas: iškvietėjo patikra mato **tikrąjį** įrankio pavadinimą ir
argumentus patvirtinimo užklausoje, todėl prieš patvirtindami atidžiai juos perskaitykite. Norint naudoti įrankių paiešką, pavyzdžių kodo keisti nereikia.
`call_tool` užklausą. Norint naudoti įrankių paiešką, pavyzdžių kodo keisti nereikia.

## Autentifikuokitės naudotojo vardu

Jūsų agentas prie įrankių rinkinio visada prisijungia naudodamas savo „Entra“ tapatybę (jūsų
kūrėjo kredencialą, kai vykdote programą lokaliai). Kai kuriems tolesniems įrankiams taip pat reikia
žinoti, **kuris naudotojas** pateikė užklausą, pavyzdžiui, kad būtų skaitomi tik to naudotojo el. laiškai arba
failai. Tai nustatoma įrankio **projekto ryšyje,**, o ne agento
kode ([„Microsoft Entra“ naudotojo delegavimo konfigūravimas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Pasirinkite ryšio autentifikavimo tipą
([Pasirinkite autentifikavimo tipą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Autentifikavimo tipas | Kas veikia | Pastabos |
| --- | --- | --- |
| `UserEntraToken` | Foundry arba agento tapatybė naudotojo vardu | Naudojamas naudotojo kontekstas iš gaunamos agento užklausos |
| `AgentOnBehalfOfUser` (**Peržiūros versija**) | Agento tapatybė naudotojo vardu | Reikalinga `AgentBlueprint` galinio punkto schema |
| `OAuth2` | Pokalbio metu naudotojas prisijungia prie įrankio | Naudotojas atskirai suteikia OAuth sutikimą |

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

*Tekstinis aprašas:* naudotojas prisijungia prie kliento programos, kuri siunčia
užklausą priglobtam agentui. Agentas iškviečia įrankių rinkinį naudodamas savo atpažinimo žetoną ir
užklausos iškvietimo ID. Įrankių rinkinys suranda įrankio ryšį, gauna
šio naudotojo deleguotąjį žetoną ir iškviečia tolesnį įrankį. Įrankis grąžina
tik tuos duomenis, kuriuos tas naudotojas gali matyti.

Atminkite šias taisykles:

- Priglobto agento integracijos perduoda įrankių rinkiniui užklausos iškvietimo ID
  jūsų vardu (antraštėje `x-agent-foundry-call-id` antraštę). Niekada neįrašykite jo tiesiogiai į kodą ir nenaudokite pakartotinai
  iš kitos užklausos.
- [OpenAPI įrankiai nepalaiko OAuth tapatybės perdavimo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  net ir įrankių rinkinyje. Jiems naudokite anoniminį autentifikavimą, autentifikavimą raktu arba valdomąją tapatybę.
  autentifikavimą.
- Išbandykite su dviem skirtingais naudotojais ir įsitikinkite, kad kiekvienas mato tik savo duomenis.
  Nerašykite žetonų ar sutikimo nuorodų į žurnalus.

Sąvokų paaiškinimus rasite skiltyse
[Naudotojo delegavimo parinktys](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ir
[Agento prijungimas prie įrankių rinkinio](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Peržiūros funkcijos

Šios įrankių rinkinio funkcijos yra **peržiūros versijos**. Jos gali keistis ir gali būti
neprieinamos visuose regionuose:

- **Įgūdžiai** (**Peržiūra**):
  [Įgūdžiai](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Valdomosios jungtys** (**Peržiūra**): valdomi MCP serveriai, kuriuos teikia
  [jungčių vardų sritys](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Ilgai vykdomos užduotys** (**Peržiūra**):
  [Ilgai vykdomos operacijos](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn susieja šią funkciją su MCP specifikacija `2025-11-25`Šis kursas
  neišbandė jos su `2026-07-28`; žr.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentifikavimas (**Peržiūra**): žr.
  [Prisijunkite naudotojo vardu](#sign-in-on-the-users-behalf).

Pavyzdžiai nepriklauso nuo jokių peržiūros funkcijų.

## Paleiskite pavyzdžius

1. Sukurkite įrankių rinkinį arba naudokite esamą, kuriame yra bent vienas įrankis. Kad pamatytumėte, kaip veikia patvirtinimo patikra, pažymėkite vieną įrankį
   Kad pamatytumėte, kaip veikia patvirtinimo patikra, pažymėkite vieną įrankį `require_approval=always`. Vadovaukitės
   [Gauti įrankių rinkinio galinį punktą](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   3.16 pamokoje.
2. Vadovaukitės [Python README](python/README.md) arba
   [.NET README](dotnet/README.md) kad nustatytumėte `.env`, paleiskite agentą ir vykdykite
   iškvietėją.
3. Užduokite klausimą, kuriam reikia patvirtinimo įrankio. Pirmiausia atsakykite `n` ir patvirtinkite, kad
   įrankis nepaleidžiamas. Tada paklauskite dar kartą ir atsakykite `y`.
4. Paleiskite neprisijungus vykdomus testus. Jie patikrina patvirtinimo taisykles be Azure.

## Kitos kalbos

Microsoft palaiko įrankių rinkinio integracijas tik su **Python ir .NET** todėl šioje
pamokoje nėra TypeScript, Java ar Rust pavyzdžių. Kitai kalbai
reikėtų paprasto MCP Streamable HTTP kliento, atskiro prisijungimo prie Entra, skirto
`https://ai.azure.com/.default`ir atskiro priglobto agento
vykdymo aplinkos sutarties
([Naudokite įrankių rinkinį su priglobtu agentu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Kitų kalbų pavyzdžiai planuojami. Jie laukia išbandymo pagal
MCP specifikaciją `2026-07-28`; eigą stebėkite
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Išvalykite baigę

Ištrinkite tai, ką sukūrėte, kad už tai nebemokėtumėte. Naudokite
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ar naujesnę versiją su `microsoft.foundry` plėtiniu):

1. Sustabdykite vietinį agentą (Ctrl+C) failą. Jei naudojote Python pagrindinį procesą, galite ištrinti ir jo vietinės būsenos aplanką `.env`
   failą. Jei naudojote Python pagrindinį procesą, galite ištrinti ir jo vietinės būsenos aplanką
   (`~/.agentserver/state_stores`, arba aplanką, esantį `AGENTSERVER_STATE_ROOT`).
2. Ištrinkite įrankių rinkinį. Po to jo galinis punktas nustos veikti:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Jei įrankių rinkinys deklaruotas jūsų `azure.yaml`, `azd deploy --all`
   jį sukuria iš naujo; pašalinkite jį iš `azure.yaml` taip pat.
3. Ištrinkite visas jungtis, kurias sukūrėte tik šiai pamokai:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Jei `azd` sukūrėte Foundry projektą šiai pamokai, vykdykite `azd down` iš
   to aplanko. Tai visam laikui ištrina projekto išteklių grupę ir
   viską joje, todėl nevykdykite šios komandos bendrai naudojamame projekte. Jei pasirinkote
   esamą **esamą** projektą, `azd down` palieka projektą, jo išteklių grupę
   ir visus įdiegtus priglobtus agentus; atskirai ištrinkite tuos, kurių jums nebereikia
   atskirai (pavyzdžiui, Foundry portale).
5. Jei sukūrėte išteklių grupę tik šiai pamokai, galite ją ištrinti
   vietoj to Azure portale.

Žr. [Išteklių išvalymas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Trikčių diagnostika

| Požymis | Ką patikrinti |
| --- | --- |
| Agentas uždaromas dėl trūkstamo parametro klaidos | Nukopijuokite `.env.example` į `.env` ir užpildykite visas reikšmes. |
| HTTP 401 arba 403 klaida iš įrankių rinkinio | Prisijunkite iš naujo naudodami `az login`, ir patikrinkite savo vaidmenį projekte. Žr. [Agento autentifikavimas įrankių rinkinyje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agentas paleidžiamas, bet neturi įrankių | Patikrinkite `TOOLBOX_NAME` ir ar numatytojoje versijoje yra įrankių. Žr. [Ryšio trikčių diagnostika](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nerodomas patvirtinimo raginimas | Įrankis nepažymėtas `require_approval=always` versijoje, kurią naudoja agentas. Patikrinkite versiją arba prisegkite ją. |
| Patvirtinimo atsakymas atmetamas | Iškvietėjas pateikė atsakymą naujame pokalbyje arba saugykla buvo išjungta. Pateikite jį su `previous_response_id` ir nenustatykite `store` į `false`. |
| Iškvietėjas atsisako nepaklausęs | Įvestis nėra interaktyvi (duomenys perduodami vamzdžiu arba vykdoma CI aplinkoje). Paleiskite iškvietėją terminale. |
| Visa kita | Žr. [3.16 pamokos trikčių diagnostiką](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ir [Trikčių diagnostika](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Niekada neįtraukite prieigos žetonų į pagalbos užklausas. |

## Pasitikrinkite, ką išmokote

1. Įrankis pažymėtas `require_approval=always`. Kas sustabdo nepatvirtintą iškvietimą?
   *Jūsų kodas: iškvietėjas klausia naudotojo ir patvirtina iškvietimą tik gavęs aiškų „taip“.
   Įrankių rinkinio galinis punktas iškvietimo neužblokuoja.*
2. Jūsų iškvietėjas veikia CI aplinkoje be terminalo. Ką turėtų daryti patvirtinimo patikra?
   *Atmesti iškvietimą.*
3. Sukūrėte įrankių rinkinio 3 versiją, bet agentai vis dar naudoja 2 versiją. Kodėl?
   *3 versija nenustatyta kaip numatytoji. Nustatykite ją kaip numatytąją arba prisegkite agentus prie
   3 versijos kūrėjo galinio punkto.*
4. Kada reikėtų įjungti įrankių paiešką? *Kai įrankių rinkinyje yra daug įrankių (Sužinokite
   siūloma naudoti, kai įrankių yra daugiau nei 10–15).*

## Santrauka ir kitas žingsnis

Paleidote priglobtą agentą, kuris gauna įrankius iš Foundry įrankių rinkinio, ir
įtraukėte patvirtinimo patikrą į savo kodą, nes įrankių rinkinys jos neužtikrina
`require_approval`. Taip pat sužinojote, kaip prisegti versijas, ieškoti dideliuose įrankių rinkiniuose,
ir prisijungti naudotojo vardu. Nepamirškite [išvalyti](#clean-up-when-you-finish),
, tada grįžkite į [Išplėstinių temų apžvalgą](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->