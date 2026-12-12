# Creați un agent găzduit cu Foundry Toolbox

**Opțional – necesită cloud.** Această lecție nu face parte din traseul gratuit pentru începători.

**Etapa 5 · Avansat · Opțional.** **Durată estimată:** 60–90 de minute,
fără a include configurarea resurselor cloud. **Condiție prealabilă:**
[Ce este Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lecția 3.16) și
[Integrarea MCP cu agenții Foundry](../mcp-foundry-agent-integration/README.md)
(lecția 5.13).

> [!WARNING]
> **Necesită Azure (resurse plătite).** Ai nevoie de un abonament Azure, de un
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> proiect cu un toolbox și un model implementat. Aceste resurse pot genera costuri
> cât timp există. Sari peste această lecție dacă urmezi traseul gratuit pentru
> începători; nicio lecție ulterioară din curs nu depinde de ea. După ce termini, urmează instrucțiunile din
> [Curățarea resurselor după finalizare](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Atenție privind endpointul găzduit:** Această țintă se aplică codului local și
instrumentelor din acest curs, nu serviciului găzduit de Microsoft. Lecția nu certifică ce revizie MCP folosește endpointul găzduit Foundry Toolbox, iar cursul nu a
testat acel endpoint în raport cu
mostrele de aici apelează toolboxul `2026-07-28`.
prin intermediul bibliotecilor de agenți Microsoft, așa că nu afișează o versiune a protocolului.
Înainte să te bazezi pe orice `2026-07-28` comportament, verifică
[documentația Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
și execută
[scriptul de listare din lecția 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
care afișează versiunea negociată de toolbox. Urmărește progresul în
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce vei învăța

La sfârșitul acestei lecții, vei putea să:

- execuți un agent găzduit în Python sau .NET, care își obține instrumentele dintr-un
  toolbox.
- Demonstrezi că `require_approval=always` nu oprește de la sine apelarea unui instrument și
  adaugi o verificare a aprobării de către apelant, care îi cere mai întâi acordul utilizatorului.
- Fixezi un agent la o singură versiune de toolbox și explici cum funcționează promovarea.
- Explici când să activezi căutarea instrumentelor pentru un toolbox mare.
- Descrii cum se autentifică un toolbox la un instrument din aval în numele unui utilizator.

## Toolkit, Toolbox și bridge sunt lucruri diferite

**Foundry Toolkit** este o extensie pentru VS Code care poate genera cod de pornire pentru un
toolbox. **Foundry Toolbox** este endpointul MCP gestionat folosit în această lecție. Elementul
**MCP bridge** din [lecția 5.13](../mcp-foundry-agent-integration/README.md) este
un tipar din curs în care propriul cod transmite instrumente MCP unui agent. Consultă
[tabelul comparativ](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
și intrările din glosar pentru
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) și
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Cum se integrează exemplul

Fiecare exemplu conține două programe:

- Un **agent găzduit** care oferă protocolul Responses la adresa
  `http://localhost:8088`. Se conectează la toolboxul tău prin MCP, folosind un
  token Microsoft Entra, și permite modelului să aleagă instrumentele.
- Un **apelant** simplu, care trimite o întrebare agentului. Când agentul vrea
  să execute un instrument care necesită aprobare, apelantul afișează numele și
  argumentele instrumentului și îți cere acordul `y/N` înainte de a executa ceva.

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

*Descriere textuală:* îi adresezi o întrebare apelantului, iar acesta o trimite către
agentul găzduit. Agentul enumeră instrumentele din toolbox. Când modelul alege un
instrument care necesită aprobare, agentul returnează o solicitare de aprobare în loc să îl
apeleze. Apelantul îți arată numele și argumentele instrumentului și îți cere `y`.
să trimiți răspunsul înapoi în aceeași conversație. Agentul apelează instrumentul
numai dacă ai aprobat; în caz contrar, răspunde fără instrument.

| Limbaj | Agent găzduit | Apelant | Verificarea aprobării |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Pașii de configurare și de execuție se găsesc în [README-ul pentru Python](python/README.md) și în
[README-ul pentru .NET](dotnet/README.md).

## Aprobarea ține de codul tău

Într-un toolbox, poți marca un instrument cu `require_approval=always`
([Configure require_approval pentru un instrument](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Această setare reprezintă **metadate**. Endpointul MCP al toolboxului **nu blochează**
`tools/call` acel instrument, așa că un agent îl poate apela fără ca cineva să fie
întrebat. Nici o propoziție din promptul de sistem, precum „cere întotdeauna acordul mai întâi”, nu
impune acest lucru. Codul care execută agentul trebuie să se oprească, să îi ceară
acordul utilizatorului și să continue numai după un răspuns afirmativ. Consultă
[Aplicarea aprobării pentru instrumente](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Cadrele de lucru pentru agenți ajută, dar ele nu efectuează verificarea:

- În Python, `FoundryToolbox` citește `require_approval` metadatele
  instrumentului atunci când nu setezi `approval_mode`și transformă apelul instrumentului într-o
  `mcp_approval_request`.
- În .NET, `AddFoundryToolboxes` încapsulează `always` instrumentele astfel încât acestea să genereze o
  solicitare de aprobare în loc să fie executate.

Ambele doar **creează** solicitarea. Tot trebuie să i-o afișezi cuiva
și să trimiți un răspuns înapoi. În aceste exemple, apelantul se ocupă de asta, iar decizia
este luată de o funcție mică pe care o poți testa:

- Aprobă numai când introduci `y` sau `yes`.
- Respinge **orice altceva** inclusiv o linie goală.
- Respinge **atunci când nu există nicio persoană căreia să i se poată cere acordul** de exemplu, când intrarea este redirecționată prin pipe sau când (programul rulează în CI
  programul rulează în CI).
- Respinge **o solicitare pe care nu a primit-o sau una căreia îi lipsește numele instrumentului ori** argumentele nu sunt un obiect JSON.
  argumentele nu sunt un obiect JSON.
- Trimite răspunsul ca `mcp_approval_response` cu valoarea corespunzătoare pentru
  `approval_request_id`, în aceeași conversație (`previous_response_id`).

Python (`approval.py`, în formă prescurtată; versiunea completă afișează și motivul respingerii):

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

.NET (`ApprovalGate.cs`) urmează aceleași reguli în `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Nu dezactiva stocarea răspunsurilor.** Agentul găzduit păstrează fiecare solicitare de aprobare în așteptare, pentru a o putea asocia răspunsului tău. Dacă apelantul trimite
> solicitarea de aprobare în așteptare, pentru a o putea asocia răspunsului tău. Dacă apelantul trimite
> `"store": false`, gazda Python nu salvează starea respectivă, iar
> `mcp_approval_response` nu poate fi asociat. Exemplele nu setează niciodată `store`.

Learn recomandă utilizarea opțiunii `require_approval: never` cu excepția cazului în care mediul tău de execuție poate întrerupe
execuția, colecta un răspuns și relua execuția. Aceste exemple pot face acest lucru, de aceea păstrează
`always`. Compară această abordare cu celelalte materiale despre aprobare din curs:

- Ghidul privind aprobarea din [Adăugarea unui LLM la clientul tău](../../03-GettingStarted/03-llm-client/README.md).
- Aprobarea cu tipuri definite din`yes` lecția 5.13 [lecția 5.13](../mcp-foundry-agent-integration/README.md).
- [Aprobarea ține de agentul tău](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  din lecția 3.16.
- Modulul de [securitate](../../02-Security/README.md).

## Fixarea unei versiuni de toolbox

Fiecare modificare a unui toolbox creează o versiune nouă, imuabilă **versiune**
([Gestionarea versiunilor toolboxului](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Prima versiune devine versiunea `default_version`a toolboxului. Versiunile ulterioare nu
ajung la agenți până când nu
[promovezi una la versiunea implicită](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Un toolbox are două endpointuri
([Obținerea endpointului MCP al toolboxului](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rol | Endpoint | Comportament |
| --- | --- | --- |
| Consumator | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Oferă întotdeauna versiunea curentă `default_version` |
| Dezvoltator | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Oferă exact versiunea respectivă |

Alege endpointul potrivit
([Alege endpointul toolboxului](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Urmează versiunea implicită** (endpointul pentru consumatori). Promovarea unei versiuni noi modifică
  instrumentele agentului tău fără o redeployare. În mod implicit, ambele exemple funcționează astfel.
- **Fixează o versiune** (endpointul pentru dezvoltatori). Agentul tău păstrează aceleași instrumente
  până când îi schimbi configurația. Folosește această opțiune pentru a testa o versiune înainte să o
  promovezi sau pentru a implementa modificările treptat, câte un agent pe rând.

În exemplul Python, fixează o versiune setând `TOOLBOX_ENDPOINT` la
endpointul pentru dezvoltatori; acesta are prioritate față de `TOOLBOX_NAME`. Exemplul .NET
folosește `AddFoundryToolboxes` cu un nume de toolbox, care se conectează la endpointul pentru consumatori
și urmează versiunea implicită.

## Găsirea instrumentelor într-un toolbox mare

Când un toolbox conține multe instrumente, trimiterea tuturor descrierilor lor către model
consumă inutil context și crește probabilitatea alegerilor greșite.
[Căutarea instrumentelor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
rezolvă această problemă. Adaugă `{"type": "toolbox_search"}` la toolbox sau selectează **Căutarea
instrumentelor** în Foundry Toolkit. Apoi `tools/list` ascunde instrumentele toolboxului și
returnează în schimb două instrumente ajutătoare
([Cum funcționează căutarea instrumentelor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` primește o interogare în limbaj natural `query` și un număr opțional `limit`
  (implicit 5, maximum 10) și returnează definițiile instrumentelor care se potrivesc cel mai bine,
  ordonate folosind BM25.
- `call_tool` execută un instrument descoperit după nume.

Learn recomandă căutarea instrumentelor când un toolbox are peste 10–15 instrumente. Pentru a facilita găsirea instrumentelor
importante, setează `pin` sau `additional_search_text` pentru un instrument
([Reglarea fină a descoperirii instrumentelor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Aprobarea rămâne valabilă: verificarea apelantului afișează numele instrumentului **real** și
argumentele din solicitarea de aprobare, așa că citește-le cu atenție înainte să aprobi o
`call_tool` solicitare. Exemplele nu necesită modificări de cod pentru a folosi căutarea instrumentelor.

## Autentificarea în numele utilizatorului

Agentul tău se autentifică întotdeauna la toolbox cu propria identitate Entra (folosind acreditarea ta de
dezvoltator când rulezi local). Unele instrumente din aval trebuie și
să știe **care utilizator** face solicitarea, de exemplu, pentru a citi doar e-mailurile sau
fișierele acelui utilizator. Configurezi această opțiune în **conexiunea proiectului**, instrumentului, nu în
codul agentului ([Configurarea delegării utilizatorului Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Alege un tip de autentificare pentru conexiune
([Alegerea unui tip de autentificare](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Tip de autentificare | Cine acționează | Note |
| --- | --- | --- |
| `UserEntraToken` | Foundry sau identitatea agentului, în numele utilizatorului | Folosește contextul utilizatorului din solicitarea primită de agent |
| `AgentOnBehalfOfUser` (**Previzualizare**) | Identitatea agentului, în numele utilizatorului | Necesită schema `AgentBlueprint` endpointului |
| `OAuth2` | Utilizatorul se autentifică la instrument în timpul conversației | Utilizatorul acordă separat consimțământul OAuth |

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

*Descriere textuală:* utilizatorul se autentifică în aplicația client, care trimite solicitarea
către agentul găzduit. Agentul apelează toolboxul cu propriul token și cu
ID-ul apelului din solicitare. Toolboxul găsește conexiunea instrumentului, obține un
token delegat pentru acel utilizator și apelează instrumentul din aval. Instrumentul returnează
numai datele pe care utilizatorul respectiv le poate vedea.

Ține cont de aceste reguli:

- Integrările pentru agenții găzduiți transmit toolboxului ID-ul apelului din solicitare
  pentru (antetul `x-agent-foundry-call-id` pentru). Nu îl codifica niciodată în mod fix și nu îl reutiliza
  dintr-o altă solicitare.
- [Instrumentele OpenAPI nu acceptă transmiterea identității OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  nici măcar într-un toolbox. Folosește autentificarea anonimă, bazată pe chei sau cu identitate gestionată
  pentru acestea.
- Testează cu doi utilizatori diferiți și verifică dacă fiecare vede numai propriile date.
  Nu înregistra tokenuri sau linkuri de consimțământ.

Pentru concepte, consultă
[Opțiunile de delegare a utilizatorului](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
și
[Conectarea agentului la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Funcționalități în previzualizare

Aceste funcționalități ale toolboxului sunt în **previzualizare**. Se pot schimba și este posibil să nu fie
disponibile în toate regiunile:

- **Abilități** (**Previzualizare**):
  [Abilități](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Conectori gestionați** (**Previzualizare**): servere MCP gestionate, susținute de
  [spații de nume pentru conectori](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Sarcini de lungă durată** (**Previzualizare**):
  [Operațiuni de lungă durată](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn conectează această caracteristică la specificația MCP `2025-11-25`. Acest curs
  nu a testat-o în raport cu `2026-07-28`; consultați
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentificarea (**Previzualizare**): consultați
  [Conectarea în numele utilizatorului](#sign-in-on-the-users-behalf).

Exemplele nu depind de nicio caracteristică aflată în previzualizare.

## Rularea exemplelor

1. Creați sau reutilizați un toolbox cu cel puțin un instrument. Pentru a vedea verificarea aprobării
   în funcțiune, marcați un instrument `require_approval=always`. Urmați
   [Obținerea endpointului toolbox-ului](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   din lecția 3.16.
2. Urmați [Python README](python/README.md) sau
   [.NET README](dotnet/README.md) pentru configurare `.env`, porniți agentul și rulați
   apelantul.
3. Puneți o întrebare care necesită instrumentul de aprobare. Răspundeți `n` mai întâi și confirmați că
   instrumentul nu rulează. Apoi întrebați din nou și răspundeți `y`.
4. Rulați testele offline. Acestea verifică regulile de aprobare fără Azure.

## Alte limbaje

Microsoft întreține integrări pentru toolbox în **Python și .NET** doar, așa că această
lecție nu include exemple pentru TypeScript, Java sau Rust. Un alt limbaj
ar avea nevoie de un client MCP Streamable HTTP simplu, de propria autentificare Entra pentru
`https://ai.azure.com/.default`și de propria implementare a contractului de execuție pentru agentul
găzduit
([Folosiți un toolbox cu un agent găzduit](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sunt planificate exemple pentru alte limbaje. Acestea așteaptă testarea în raport cu
specificația MCP `2026-07-28`; urmăriți progresul în
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Curățarea la final

Ștergeți ce ați creat, ca să nu mai plătiți pentru acele resurse. Folosiți
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` versiunea 1.25 sau o versiune ulterioară, împreună cu `microsoft.foundry` extensia):

1. Opriți agentul local (Ctrl+C) și ștergeți fișierul `.env`
   . Dacă ați rulat gazda Python, puteți șterge și folderul local cu starea acesteia
   (`~/.agentserver/state_stores`, sau folderul din `AGENTSERVER_STATE_ROOT`).
2. Ștergeți toolbox-ul. Endpointul acestuia nu va mai funcționa după aceea:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Dacă toolbox-ul este declarat în `azure.yaml`, `azd deploy --all`
   îl creează din nou; eliminați-l și din `azure.yaml` .
3. Ștergeți conexiunile pe care le-ați creat doar pentru această lecție:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Dacă `azd` ați creat proiectul Foundry pentru această lecție, rulați `azd down` din
   acel folder. Acesta șterge definitiv grupul de resurse al proiectului și
   tot ce conține, așa că nu-l rulați pentru un proiect partajat. Dacă ați selectat
   un **proiect** existent, `azd down` lasă proiectul și grupul său de resurse
   precum și orice agent găzduit pe care l-ați implementat; ștergeți separat resursele de care nu mai aveți nevoie
   separat (de exemplu, în portalul Foundry).
5. Dacă ați creat un grup de resurse doar pentru această lecție, îl puteți șterge din
   portalul Azure.

Consultați [Curățarea resurselor](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Depanare

| Simptom | Ce trebuie verificat |
| --- | --- |
| Agentul se închide cu o eroare privind o setare lipsă | Copiați `.env.example` în `.env` și completați fiecare valoare. |
| Răspuns HTTP 401 sau 403 de la toolbox | Autentificați-vă din nou cu `az login`, apoi verificați rolul atribuit în proiect. Consultați [Autentificarea agentului la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agentul pornește, dar nu are instrumente | Verificați `TOOLBOX_NAME` și asigurați-vă că versiunea implicită are instrumente. Consultați [Depanarea conexiunii](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nu apare nicio solicitare de aprobare | Instrumentul nu este marcat `require_approval=always` în versiunea folosită de agent. Verificați versiunea sau fixați-o. |
| Răspunsul de aprobare este respins | Apelantul a trimis răspunsul într-o conversație nouă sau stocarea era dezactivată. Trimiteți răspunsul cu `previous_response_id` și nu setați `store` la `false`. |
| Apelantul refuză fără să întrebe | Intrarea nu este interactivă (este redirecționată prin pipe sau rulează în CI). Rulați apelantul într-un terminal. |
| Orice altceva | Consultați [depanarea din lecția 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) și [Depanare](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Nu includeți niciodată tokenuri în solicitările de asistență. |

## Verificați dacă ați înțeles

1. Un instrument este marcat `require_approval=always`. Ce împiedică un apel neaprobat?
   *Codul vostru: apelantul întreabă utilizatorul și aprobă apelul doar dacă primește un răspuns afirmativ explicit.
   Endpointul toolbox-ului nu blochează apelul.*
2. Apelantul rulează în CI, fără terminal. Ce ar trebui să facă verificarea aprobării?
   *Să respingă apelul.*
3. Ați creat versiunea 3 a unui toolbox, dar agenții folosesc în continuare versiunea 2. De ce?
   *Versiunea 3 nu este promovată ca implicită. Promovați-o sau fixați agenții la
   endpointul pentru dezvoltatori al versiunii 3.*
4. Când ar trebui să activați căutarea instrumentelor? *Când un toolbox are multe instrumente (Learn
   recomandă mai mult de 10–15).*

## Rezumat și pasul următor

Ați rulat un agent găzduit care își obține instrumentele dintr-un toolbox Foundry și
ați adăugat în propriul cod o verificare a aprobării, deoarece toolbox-ul nu impune
`require_approval`. De asemenea, ați văzut cum să fixați versiunile, să căutați în toolbox-uri mari,
și să vă autentificați în numele unui utilizator. Nu uitați să [curățați resursele](#clean-up-when-you-finish),
apoi reveniți la prezentarea generală a [subiectelor avansate](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->