# Byg en hostet agent med Foundry Toolbox

**Valgfrit – cloud påkrævet.** Denne lektion er uden for det gratis begynderforløb.

**Trin 5 · Avanceret · Valgfrit.** **Anslået tidsforbrug:** 60–90 minutter,
eksklusive klargøring af cloudressourcer. **Forudsætning:**
[Hvad er Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lektion 3.16) og
[Integrer MCP med Foundry-agenter](../mcp-foundry-agent-integration/README.md)
(lektion 5.13).

> [!WARNING]
> **Kræver Azure (betalte ressourcer).** Du skal bruge et Azure-abonnement, et
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekt med en toolbox og en udrullet model. Disse ressourcer kan koste penge,
> mens de eksisterer. Spring denne lektion over, hvis du følger det gratis
> begynderforløb; intet senere i kurset afhænger af den. Når du er færdig, skal du følge
> [Ryd op, når du er færdig](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Denne lektion er målrettet [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold om hostet endpoint:** Dette mål gælder for kursets lokale kode og
værktøjer, ikke for Microsofts hostede tjeneste. Denne lektion fastslår ikke, hvilken MCP-
revision det hostede Foundry Toolbox-endpoint bruger, og kurset har ikke
testet dette endpoint mod `2026-07-28`. Eksemplerne her kalder toolboxen
via Microsofts agentbiblioteker, så de udskriver ikke en protokolversion.
Før du baserer dig på en `2026-07-28` adfærd, skal du tjekke
[dokumentationen til Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
og køre
[listescriptet fra lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
som udskriver den version, toolboxen forhandler sig frem til. Følg dine fremskridt i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Det lærer du

Når du er færdig med denne lektion, kan du:

- Køre en hostet agent i Python eller .NET, der henter sine værktøjer fra en Foundry-
  toolbox.
- Vise, at `require_approval=always` ikke i sig selv forhindrer et værktøjskald, og
  tilføje et godkendelsestjek på kaldersiden, der spørger brugeren først.
- Fastlåse en agent til én toolboxversion og forklare, hvordan promovering fungerer.
- Forklare, hvornår værktøjssøgning skal aktiveres for en stor toolbox.
- Beskrive, hvordan en toolbox logger på et nedstrømsværktøj på en brugers vegne.

## Toolkit, Toolbox og bridge er forskellige ting

**Foundry Toolkit** er en VS Code-udvidelse, der kan generere startkode til en
toolbox. **Foundry Toolbox** er det administrerede MCP-endpoint, der bruges i denne lektion.
**MCP bridge** i [lektion 5.13](../mcp-foundry-agent-integration/README.md) er
et kursusmønster, hvor din egen kode videregiver MCP-værktøjer til en agent. Se
[sammenligningstabellen](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
og ordbogsopslagene for
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) og
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Sådan hænger eksemplet sammen

Hvert eksempel består af to programmer:

- En **hostet agent** der betjener Responses-protokollen på
  `http://localhost:8088`. Den opretter forbindelse til din toolbox via MCP med et
  Microsoft Entra-token og lader modellen vælge værktøjer.
- En lille **kalder** der sender et spørgsmål til agenten. Når agenten vil
  køre et værktøj, der kræver godkendelse, viser kalderen værktøjets navn og
  argumenter og spørger dig `y/N` før noget køres.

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

*Tekstalternativ:* du stiller kalderen et spørgsmål, og kalderen sender det til
den hostede agent. Agenten viser toolboxens værktøjer. Når modellen vælger et
værktøj, der kræver godkendelse, returnerer agenten en godkendelsesanmodning i stedet for at
kalde det. Kalderen viser dig værktøjets navn og argumenter og beder om `y`.
Den sender dit svar tilbage i den samme samtale. Agenten kalder værktøjet
kun, hvis du godkendte det; ellers svarer den uden værktøjet.

| Sprog | Hostet agent | Kalder | Godkendelsestjek |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Opsætnings- og kørselsvejledninger findes i [Python-README-filen](python/README.md) og i
[.NET-README-filen](dotnet/README.md).

## Godkendelse er dit kodes ansvar

I en toolbox kan du markere et værktøj `require_approval=always`
([Konfigurer require_approval på et værktøj](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Denne indstilling er **metadata**. Toolboxens MCP-endpoint **blokerer ikke**
`tools/call` for det pågældende værktøj, så en agent kan stadig kalde det, uden at nogen bliver
spurgt. En sætning i systemprompten som "spørg altid først"
håndhæver heller ikke noget. Koden, der kører agenten, skal sætte den på pause, spørge
brugeren og først fortsætte efter et ja. Se
[Håndhæv værktøjsgodkendelse](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agentframeworkene hjælper, men de udfører ikke selve kontrollen:

- I Python `FoundryToolbox` læser `require_approval` værktøjets metadata
  når du ikke angiver `approval_mode`, og omdanner et kald til det værktøj til en
  `mcp_approval_request`.
- I .NET `AddFoundryToolboxes` indpakker `always` værktøjer, så de afgiver en
  godkendelsesanmodning i stedet for at køre.

Begge opretter kun **anmodningen** . Der skal stadig være noget, der viser den til en person
og sender et svar tilbage. I disse eksempler er det kalderen, og beslutningen
træffes af én lille funktion, du kan teste:

- Den godkender kun, når du skriver `y` eller `yes`.
- Den **afviser** alt andet, herunder en tom linje.
- Den **afviser** når der ikke er nogen at spørge (for eksempel hvis input videresendes via en pipe, eller
  programmet kører i CI).
- Den **afviser** en anmodning, den ikke har modtaget, eller en med manglende værktøjsnavn eller
  argumenter, der ikke er et JSON-objekt.
- Den sender svaret som en `mcp_approval_response` med det tilsvarende
  `approval_request_id`, i den samme samtale (`previous_response_id`).

Python (`approval.py`, forkortet; den fulde version udskriver også årsagen til afvisningen):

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

.NET (`ApprovalGate.cs`) følger de samme regler i `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Deaktiver ikke lagring af svar.** Den hostede agent gemmer hver afventende
> godkendelsesanmodning, så den kan knytte dit svar til den. Hvis kalderen sender
> `"store": false`, gemmer Python-værten ikke denne tilstand, og dit
> `mcp_approval_response` kan ikke knyttes til anmodningen. Eksemplerne angiver aldrig `store`.

Learn anbefaler at bruge `require_approval: never` medmindre dit runtime-miljø kan sætte agenten på pause,
indsamle et svar og fortsætte. Disse eksempler kan det, og derfor beholder de
`always`. Sammenlign dette med kursets øvrige materiale om godkendelse:

- Vejledningen om godkendelse i [Føj en LLM til din klient](../../03-GettingStarted/03-llm-client/README.md).
- Den typede godkendelse i`yes` lektion 5.13 [Godkendelse er agentens ansvar](../mcp-foundry-agent-integration/README.md).
- [i lektion 3.16.](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  Modulet om
- sikkerhed [Fastlås en toolboxversion](../../02-Security/README.md).

## Hver ændring af en toolbox opretter en ny, uforanderlig

version **Administrer toolboxversioner**
([Den første version bliver toolboxens](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
. Senere versioner `default_version`når ikke frem til agenter, før du
promoverer en til standard
[En toolbox har to endpoints](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Hent toolboxens MCP-endpoint
([Rolle](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Endpoint | Adfærd | Forbruger |
| --- | --- | --- |
| Leverer altid den aktuelle | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Udvikler `default_version` |
| Leverer præcis den version | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Vælg den, der passer |

Vælg toolboxens endpoint
([Følg standardversionen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **forbrugerendpoint** (. Promovering af en ny version ændrer)din agents værktøjer uden en ny udrulning. Begge eksempler gør dette som standard.
  Fastlås en version
- **udviklerendpoint** (. Din agent beholder de samme værktøjer,)indtil du ændrer dens konfiguration. Brug dette til at teste en version, før du
  promoverer den, eller til at udrulle ændringer én agent ad gangen.
  I Python-eksemplet fastlåser du en version ved at angive

til `TOOLBOX_ENDPOINT` udviklerendpointet; det har forrang over
. .NET-eksemplet `TOOLBOX_NAME`bruger
med et toolboxnavn, som opretter forbindelse til forbruger- `AddFoundryToolboxes` endpointet og følger standardversionen.
Find værktøjer i en stor toolbox

## Når en toolbox indeholder mange værktøjer, spilder det kontekst at sende alle deres beskrivelser til modellen,

og det øger risikoen for forkerte valg.
Værktøjssøgning
[løser dette. Føj](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
til toolboxen, eller vælg `{"type": "toolbox_search"}` Værktøjs- **søgning
i Foundry Toolkit. Derefter** skjuler `tools/list` værktøjerne i toolboxen og
returnerer i stedet to hjælpeværktøjer
([Sådan fungerer værktøjssøgning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` modtager et spørgsmål i naturligt sprog `query` og et valgfrit `limit`
  (standardværdi 5, maksimum 10) og returnerer de værktøjsdefinitioner, der passer bedst,
  rangeret med BM25.
- `call_tool` kører et fundet værktøj efter navn.

Learn anbefaler værktøjssøgning, når en toolbox har mere end 10–15 værktøjer. For at gøre
vigtige værktøjer nemme at finde kan du angive `pin` eller `additional_search_text` på et værktøj
([Finjuster værktøjsregistrering](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Godkendelse gælder stadig: kalderens kontrol viser det **faktiske** værktøjsnavn og
argumenter i godkendelsesanmodningen, så læs dem omhyggeligt, før du godkender en
`call_tool` anmodning. Eksemplerne kræver ingen kodeændringer for at bruge værktøjssøgning.

## Log på på brugerens vegne

Din agent logger altid på toolboxen med sin egen Entra-identitet (dine
udviklerlegitimationsoplysninger, når du kører lokalt). Nogle nedstrømsværktøjer skal også
vide, **hvilken bruger** der spørger, for eksempel for kun at læse den pågældende brugers mail eller
filer. Du konfigurerer dette i værktøjets **projektforbindelse,**, ikke i agentens
kode ([Konfigurer Microsoft Entra-brugerdelegering](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Vælg en godkendelsestype for forbindelsen
([Vælg en godkendelsestype](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Godkendelsestype | Hvem handler | Bemærkninger |
| --- | --- | --- |
| `UserEntraToken` | Foundry eller agentens identitet på brugerens vegne | Bruger brugerens kontekst fra den indgående agentanmodning |
| `AgentOnBehalfOfUser` (**Eksempel**) | Agentens identitet på brugerens vegne | Kræver `AgentBlueprint` endpointskemaet |
| `OAuth2` | Brugeren logger på værktøjet under samtalen | Brugeren gennemfører en separat OAuth-godkendelse |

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

*Tekstalternativ:* brugeren logger på klientappen, som sender
anmodningen til den hostede agent. Agenten kalder toolboxen med sit eget token og
anmodningens kald-id. Toolboxen slår værktøjets forbindelse op, henter et
delegeret token for brugeren og kalder nedstrømsværktøjet. Værktøjet returnerer
kun data, som brugeren må se.

Husk disse regler:

- Integreringerne med hostede agenter videregiver anmodningens kald-id til toolboxen for
  dig (den `x-agent-foundry-call-id` header). Indkod det aldrig direkte, og genbrug det aldrig
  fra en anden anmodning.
- [OpenAPI-værktøjer understøtter ikke videresendelse af OAuth-identitet](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  heller ikke i en toolbox. Brug anonym godkendelse, nøglebaseret godkendelse eller administreret identitet
  til dem.
- Test med to forskellige brugere, og bekræft, at hver bruger kun kan se sine egne data.
  Log ikke tokens eller samtykkelinks.

Se
[Muligheder for brugerdelegering](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
og
[Opret forbindelse mellem agenten og toolboxen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Funktioner i forhåndsvisning

Disse toolboxfunktioner er i **forhåndsvisning**. . De kan ændre sig, og de er muligvis ikke
tilgængelige i alle områder:

- **Færdigheder** (**Forhåndsvisning**):
  [Færdigheder](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Administrerede connectorer** (**Forhåndsvisning**): administrerede MCP-servere drevet af
  [connectornavnerum](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Langvarige opgaver** (**Forhåndsvisning**):
  [Langvarige handlinger](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn knytter denne funktion til MCP-specifikationen `2025-11-25`. Dette kursus
  har ikke testet den mod `2026-07-28`; se
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** godkendelse (**Forhåndsvisning**): se
  [Log på på brugerens vegne](#sign-in-on-the-users-behalf).

Eksemplerne afhænger ikke af nogen funktion i forhåndsvisning.

## Kør eksemplerne

1. Opret eller genbrug en værktøjskasse med mindst ét værktøj. Hvis du vil se godkendelseskontrollen
   fungere, skal du markere ét værktøj `require_approval=always`. Følg
   [Hent værktøjskassens endpoint](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   i lektion 3.16.
2. Følg [Python README](python/README.md) eller
   [.NET README](dotnet/README.md) for at konfigurere `.env`, starte agenten og køre
   det kaldende program.
3. Stil et spørgsmål, der kræver godkendelsesværktøjet. Besvar `n` først, og bekræft, at værktøjet ikke køres. Stil derefter spørgsmålet igen, og besvar
   igen. `y`.
4. Kør offline-testene. De kontrollerer godkendelsesreglerne uden Azure.

## Andre sprog

Microsoft vedligeholder værktøjskasseintegrationer til **Python og .NET** alene, så denne
lektion indeholder ikke eksempler på TypeScript, Java eller Rust. Et andet sprog
ville kræve en almindelig MCP Streamable HTTP-klient, sin egen Entra-logonløsning til
`https://ai.azure.com/.default`og sin egen implementering af kontrakten for det hostede agent-
runtime
([Brug en værktøjskasse med en hostet agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Eksempler på andre sprog er planlagt. De afventer test af dem mod
MCP-specifikationen `2026-07-28`; følg fremdriften i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ryd op, når du er færdig

Slet det, du har oprettet, så du ikke længere betaler for det. Brug
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 eller nyere med `microsoft.foundry` udvidelsen):

1. Stop den lokale agent (Ctrl+C) og slet din `.env`
   fil. Hvis du kørte Python-værten, kan du også slette dens lokale tilstandsmappe
   (`~/.agentserver/state_stores`, eller mappen i `AGENTSERVER_STATE_ROOT`).
2. Slet værktøjskassen. Dens endpoint holder derefter op med at fungere:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Hvis værktøjskassen er erklæret i din `azure.yaml`, `azd deploy --all`
   opretter den den igen; fjern den også fra `azure.yaml` .
3. Slet alle forbindelser, du kun oprettede til denne lektion:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Hvis `azd` oprettede Foundry-projektet til denne lektion, skal du køre `azd down` fra
   den mappe. Dette sletter projektets ressourcegruppe permanent og
   alt i den, så kør det ikke mod et delt projekt. Hvis du valgte
   et **eksisterende** projekt, `azd down` bevarer
   projektet, dets ressourcegruppe og enhver hostet agent, du har installeret; slet dem, du ikke længere har brug for,
   separat (for eksempel i Foundry-portalen).
5. Hvis du oprettede en ressourcegruppe kun til denne lektion, kan du i stedet slette den i
   Azure-portalen.

Se [Ryd op i ressourcer](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Fejlfinding

| Symptom | Hvad skal kontrolleres |
| --- | --- |
| Agenten afsluttes med en fejl om en manglende indstilling | Kopiér `.env.example` til `.env` og udfyld alle værdier. |
| HTTP 401 eller 403 fra værktøjskassen | Log på igen med `az login`, og kontrollér din rolle i projektet. Se [Godkend agenten til værktøjskassen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agenten starter, men har ingen værktøjer | Kontrollér `TOOLBOX_NAME` og at standardversionen har værktøjer. Se [Fejlfinding af forbindelsen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Der vises ingen godkendelsesprompt | Værktøjet er ikke markeret som `require_approval=always` i den version, agenten bruger. Kontrollér versionen, eller fastlås den. |
| Godkendelsessvaret afvises | Det kaldende program sendte svaret i en ny samtale, eller lagring var slået fra. Send det med `previous_response_id` og sæt ikke `store` til `false`. |
| Det kaldende program afviser uden at spørge | Input er ikke interaktivt (videresendt via pipe eller CI). Kør det kaldende program i en terminal. |
| Alt andet | Se [fejlfindingsafsnittet i lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) og [Fejlfinding](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Medtag aldrig tokens i supportanmodninger. |

## Kontrollér din forståelse

1. Et værktøj er markeret som `require_approval=always`. Hvad forhindrer et ikke-godkendt kald?
   *Din kode: Det kaldende program spørger brugeren, og kun et udtrykkeligt ja godkender kaldet.
   Værktøjskassens endpoint blokerer ikke kaldet.*
2. Dit kaldende program kører i CI uden en terminal. Hvad skal godkendelseskontrollen gøre?
   *Afvis kaldet.*
3. Du har oprettet version 3 af en værktøjskasse, men agenterne bruger stadig version 2. Hvorfor?
   *Version 3 er ikke forfremmet til standard. Forfrem den, eller fastlås agenter til
   udvikler-endpointet for version 3.*
4. Hvornår skal du slå værktøjssøgning til? *Når en værktøjskasse har mange værktøjer (Learn
   anbefaler mere end 10–15).*

## Opsummering og næste trin

Du kørte en hostet agent, der henter sine værktøjer fra en Foundry-værktøjskasse, og du
tilføjede en godkendelseskontrol i din egen kode, fordi værktøjskassen ikke håndhæver
`require_approval`. Du så også, hvordan du fastlåser versioner, søger i store værktøjskasser
og logger på på en brugers vegne. Husk at [rydde op](#clean-up-when-you-finish),
og derefter vende tilbage til [Oversigt over avancerede emner](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->