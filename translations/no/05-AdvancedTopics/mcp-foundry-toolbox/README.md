# Bygg en driftet agent med Foundry Toolbox

**Valgfritt – sky kreves.** Denne leksjonen er utenfor det gratis nybegynnersporet.

**Trinn 5 · Avansert · Valgfritt.** **Anslått tidsbruk:** 60–90 minutter,
uten klargjøring av skytjenester. **Forutsetning:**
[Hva er Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(leksjon 3.16) og
[Integrer MCP med Foundry-agenter](../mcp-foundry-agent-integration/README.md)
(leksjon 5.13).

> [!WARNING]
> **Krever Azure (betalte ressurser).** Du trenger et Azure-abonnement, et
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> prosjekt med en verktøykasse og en utrullet modell. Disse ressursene kan koste penger
> mens de eksisterer. Hopp over denne leksjonen hvis du følger det gratis nybegynner-
> sporet; ingenting senere i kurset er avhengig av den. Når du er ferdig, følger du
> [Rydd opp når du er ferdig](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Denne leksjonen retter seg mot [MCP-spesifikasjon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold om driftet endepunkt:** Dette målet gjelder den lokale koden og
verktøyene i dette kurset, ikke Microsofts driftede tjeneste. Denne leksjonen bekrefter ikke hvilken MCP-
revisjon det driftede Foundry Toolbox-endepunktet snakker, og kurset har ikke
testet dette endepunktet opp mot `2026-07-28`.
Eksemplene her kaller verktøykassen via Microsofts agentbiblioteker, så de skriver ikke ut en protokollversjon.
Før du stoler på noe `2026-07-28` oppførsel, sjekk
[dokumentasjonen for Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
og kjør
[list-skriptet fra leksjon 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
som skriver ut versjonen verktøykassen forhandler om. Følg fremdriften i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Dette lærer du

Når denne leksjonen er fullført, kan du:

- Kjøre en driftet agent i Python eller .NET som henter verktøyene sine fra en Foundry-
  verktøykasse.
- Vise at `require_approval=always` ikke stopper et verktøykall i seg selv, og
  legge til en godkjenningskontroll på klientsiden som spør brukeren først.
- Feste en agent til én verktøykasseversjon og forklare hvordan oppgradering fungerer.
- Forklare når verktøysøk bør aktiveres for en stor verktøykasse.
- Beskrive hvordan en verktøykasse logger på et nedstrømsverktøy på vegne av en bruker.

## Toolkit, Toolbox og bridge er ulike ting

**Foundry Toolkit** er en VS Code-utvidelse som kan generere startkode for en
verktøykasse. **Foundry Toolbox** er det administrerte MCP-endepunktet denne leksjonen bruker.
**MCP-bro** i [leksjon 5.13](../mcp-foundry-agent-integration/README.md) er
et kursmønster der din egen kode sender MCP-verktøy til en agent. Se
[sammenligningstabellen](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
og ordlisteoppføringene for
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) og
[MCP-bro](../../00-Introduction/glossary.md#mcp-bridge).

## Slik henger eksemplet sammen

Hvert eksempel har to programmer:

- En **driftet agent** som tilbyr Responses-protokollen på
  `http://localhost:8088`. Den kobler seg til verktøykassen din via MCP med et Microsoft Entra-token og lar modellen velge verktøy.
  En liten
- klient **som sender et spørsmål til agenten. Når agenten vil** kjøre et verktøy som krever godkjenning, viser klienten verktøynavnet og
  argumentene og spør deg
  før noe kjøres. `y/N` Tekstalternativ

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

*Du stiller klienten et spørsmål, og klienten sender det til:* den driftede agenten. Agenten viser verktøyene i verktøykassen. Når modellen velger et
verktøy som krever godkjenning, returnerer agenten en godkjenningsforespørsel i stedet for å
kalle det. Klienten viser deg verktøynavnet og argumentene og ber om
svaret ditt. Den sender svaret ditt tilbake i samme samtale. Agenten kaller verktøyet `y`.
bare hvis du godkjente; ellers svarer den uten verktøyet.
Språk

| Driftet agent | Klient | Godkjenningskontroll | Python |
| --- | --- | --- | --- |
| .NET | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| Oppsett og kjøretrinn finnes i | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Python README [og](python/README.md) .NET README
[Godkjenning er din kodes ansvar](dotnet/README.md).

## I en verktøykasse kan du merke et verktøy som

Konfigurer `require_approval=always`
([på et verktøy require_approval Denne innstillingen er](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
metadata **MCP-endepunktet i verktøykassen**. blokkerer ikke **for det verktøyet, så en agent kan fortsatt kalle det uten at noen blir**
`tools/call` spurt. En setning i systemprompten som «spør alltid først» gjør heller ikke
dette håndhevbart. Koden som kjører agenten, må stanse, spørre
brukeren og fortsette bare etter et ja. Se
Håndhev godkjenning av verktøy
[Agentrammeverkene hjelper, men de utgjør ikke kontrollen:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

I Python

- leser `FoundryToolbox` verktøyets `require_approval` metadata
  når du ikke angir `approval_mode`, og gjør et kall til det verktøyet om til en
  `mcp_approval_request`.
- I .NET `AddFoundryToolboxes` pakker inn `always` verktøy slik at de oppretter en
  godkjenningsforespørsel i stedet for å kjøre.

Begge oppretter bare **forespørselen** . Noen må fortsatt vise den til en person
og sende et svar tilbake. I disse eksemplene er det klienten, og avgjørelsen
tas av én liten funksjon du kan teste:

- Den godkjenner bare når du skriver `y` eller `yes`.
- Den **avslår** alt annet, også en tom linje.
- Den **avslår** når det ikke er noen å spørre (for eksempel når inndata sendes via en pipe eller
  programmet kjører i CI).
- Den **avslår** en forespørsel den ikke mottok, eller en forespørsel med manglende verktøynavn eller
  argumenter som ikke er et JSON-objekt.
- Den sender svaret som en `mcp_approval_response` med tilhørende
  `approval_request_id`, i samme samtale (`previous_response_id`).

Python (`approval.py`, forkortet; den fullstendige versjonen skriver også ut hvorfor den avslo):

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

.NET (`ApprovalGate.cs`) følger de samme reglene i `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Ikke slå av lagring av svar.** Den driftede agenten beholder hver ventende
> godkjenningsforespørsel, slik at den kan koble svaret ditt til den. Hvis klienten sender
> `"store": false`, lagrer ikke Python-verten denne tilstanden, og svaret ditt
> `mcp_approval_response` kan ikke kobles til. Eksemplene angir aldri `store`.

Learn anbefaler å bruke `require_approval: never` med mindre kjøretiden kan stanse,
hente et svar og fortsette. Disse eksemplene kan det, og derfor beholder de
`always`. Sammenlign dette med annet godkjenningsmateriale i kurset:

- Veiledningen om godkjenning i [Legg til en LLM i klienten din](../../03-GettingStarted/03-llm-client/README.md).
- Den typede`yes` godkjenningen i [leksjon 5.13](../mcp-foundry-agent-integration/README.md).
- [Godkjenning er agentens ansvar](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  i leksjon 3.16.
- Sikkerhetsmodulen [i](../../02-Security/README.md).

## Fest en versjon av verktøykassen

Hver endring i en verktøykasse oppretter en ny, uforanderlig **versjon**
([Administrer verktøykasseversjoner](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Den første versjonen blir verktøykassens `default_version`. Senere versjoner når ikke agentene før du
promoterer én til standard
[En verktøykasse har to endepunkter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Hent MCP-endepunktet for verktøykassen
([Rolle](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Endepunkt | Atferd | Forbruker |
| --- | --- | --- |
| Betjener alltid gjeldende | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Utvikler `default_version` |
| Betjener nøyaktig den versjonen | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Velg den som passer |

Velg endepunktet for verktøykassen
([Følg standarden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **forbrukerendepunkt** (. Promotering av en ny versjon endrer)agentens verktøy uten ny utrulling. Begge eksemplene gjør dette som standard.
  Fest en versjon
- **utviklerendepunkt** (. Agenten beholder de samme verktøyene)til du endrer konfigurasjonen. Bruk dette til å teste en versjon før du
  promoterer den, eller til å rulle ut endringer til én agent om gangen.
  I Python-eksemplet fester du en versjon ved å angi

til `TOOLBOX_ENDPOINT` utviklerendepunktet; dette har prioritet over
. .NET-eksemplet `TOOLBOX_NAME`bruker
med et verktøykassenavn, som kobler til forbruker- `AddFoundryToolboxes` endepunktet og følger standardversjonen.
Finn verktøy i en stor verktøykasse

## Når en verktøykasse inneholder mange verktøy, sløser det med kontekst å sende alle beskrivelsene deres til modellen

og øker sannsynligheten for feil valg.
Verktøysøk
[løser dette. Legg til](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
i verktøykassen, eller velg `{"type": "toolbox_search"}` Verktøy- **søk
i Foundry Toolkit. Da** skjules verktøyene i verktøykassen, og `tools/list` returneres i stedet to hjelpeverktøy
Slik fungerer verktøysøk
([tar naturlig språk som](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` og en valgfri `query` standard 5, maksimalt 10 `limit`
  (og returnerer de verktøydefinisjonene som passer best,) rangert med BM25.
  kjører et oppdaget verktøy etter navn.
- `call_tool` Learn anbefaler verktøysøk når en verktøykasse har mer enn 10–15 verktøy. For å gjøre

viktige verktøy enklere å finne, angir du
eller `pin` på et verktøy `additional_search_text` Finjuster verktøyoppdagelse
([Godkjenning gjelder fortsatt: klientens kontroll ser det](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

faktiske **verktøynavnet og** argumentene i godkjenningsforespørselen, så les dem nøye før du godkjenner en
forespørsel. Eksemplene krever ingen kodeendringer for å bruke verktøysøk.
`call_tool` Logg på på vegne av brukeren

## Agenten logger alltid på verktøykassen med sin egen Entra-identitet

din (utviklerlegitimasjon når du kjører lokalt
. Noen nedstrømsverktøy må også)vite
hvilken bruker **som spør, for eksempel for bare å lese den brukerens e-post eller** filer. Dette konfigurerer du i verktøyets
prosjektforbindelse **ikke i agentens**, kode
Konfigurer Microsoft Entra-brukerdelegering ([Velg en autentiseringstype for forbindelsen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Velg en autentiseringstype
([Autentiseringstype](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Hvem handler | Merknader | Foundry eller agentidentiteten, på vegne av brukeren |
| --- | --- | --- |
| `UserEntraToken` | Bruker brukerkonteksten fra den innkommende agentforespørselen | Forhåndsvisning |
| `AgentOnBehalfOfUser` (**Agentidentiteten, på vegne av brukeren**) | Krever | endepunktskjemaet `AgentBlueprint` Brukeren logger på verktøyet under samtalen |
| `OAuth2` | Brukeren fullfører et separat OAuth-samtykke | Tekstalternativ |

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

*brukeren logger på klientappen, som sender:* forespørselen til den driftede agenten. Agenten kaller verktøykassen med sitt eget token og
forespørselens anrops-ID. Verktøykassen slår opp verktøyets forbindelse, henter et
delegert token for den brukeren og kaller nedstrømsverktøyet. Verktøyet returnerer
bare data som brukeren har tillatelse til å se.
Ha disse reglene i mente:

Integrasjonene for driftede agenter sender forespørselens anrops-ID til verktøykassen for

- deg
  den (headeren `x-agent-foundry-call-id` . Aldri hardkod den eller gjenbruk en)fra en annen forespørsel.
  OpenAPI-verktøy støtter ikke gjennomstrømming av OAuth-identitet
- [selv i en verktøykasse. Bruk anonym autentisering, nøkkelbasert autentisering eller autentisering med administrert identitet](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  for dem.
  Test med to forskjellige brukere, og bekreft at hver av dem bare ser sine egne data.
- Ikke logg tokener eller samtykkelenker.
  Se

Alternativer for brukerdelegering
[og](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Koble agenten til verktøykassen
[Forhåndsvisningsfunksjoner](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Disse funksjonene i verktøykassen er i

forhåndsvisning **De kan endres, og det er ikke sikkert at de**. er tilgjengelige i alle regioner:
De kan endres, og det er ikke sikkert at de er tilgjengelige i alle regioner:

- **Skills** (**Forhåndsvisning**):
  [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Administrerte koblinger** (**Forhåndsvisning**): administrerte MCP-servere drevet av
  [koblingsnavneområder](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Langvarige oppgaver** (**Forhåndsvisning**):
  [Langvarige operasjoner](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn knytter denne funksjonen til MCP-spesifikasjonen `2025-11-25`. Dette kurset
  har ikke testet den mot `2026-07-28`; se
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentisering (**Forhåndsvisning**): se
  [Logg på som brukeren](#sign-in-on-the-users-behalf).

Eksemplene er ikke avhengige av noen funksjon i forhåndsvisning.

## Kjør eksemplene

1. Opprett eller bruk en eksisterende toolbox med minst ett verktøy. For å se at godkjenningskontrollen
   fungerer, merk ett verktøy `require_approval=always`. Følg
   [Hent toolbox-endepunktet](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   i leksjon 3.16.
2. Følg [Python README](python/README.md) eller
   [.NET README](dotnet/README.md) for å konfigurere `.env`, starte agenten og kjøre
   kalleren.
3. Still et spørsmål som krever godkjenningsverktøyet. Svar `n` først, og bekreft at
   verktøyet ikke kjøres. Spør deretter på nytt, og svar `y`.
4. Kjør frakoblede tester. De kontrollerer godkjenningsreglene uten Azure.

## Andre språk

Microsoft vedlikeholder toolbox-integrasjoner bare for **Python og .NET** , så denne
leksjonen inneholder ikke eksempler for TypeScript, Java eller Rust. Et annet språk
ville kreve en enkel MCP Streamable HTTP-klient, egen Entra-pålogging for
`https://ai.azure.com/.default`og en egen implementering av kontrakten for drift av
kjøretidskontrakten
([Bruk en toolbox med en agent som driftes](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Eksempler for andre språk er planlagt. De avventer testing mot
MCP-spesifikasjonen `2026-07-28`; følg fremdriften i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Rydd opp når du er ferdig

Slett det du opprettet, slik at du slipper å betale for det. Bruk
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` versjon 1.25 eller nyere med `microsoft.foundry` utvidelsen):

1. Stopp den lokale agenten (Ctrl+C) og slett `.env`
   filen. Hvis du kjørte Python-verten, kan du også slette den lokale tilstandsmappen
   (`~/.agentserver/state_stores`, eller mappen i `AGENTSERVER_STATE_ROOT`).
2. Slett toolboxen. Endepunktet slutter å fungere etterpå:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Hvis toolboxen er deklarert i `azure.yaml`, `azd deploy --all`
   oppretter den den på nytt; fjern den også fra `azure.yaml` også.
3. Slett eventuelle tilkoblinger du opprettet bare for denne leksjonen:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Hvis `azd` opprettet Foundry-prosjektet for denne leksjonen, kjører du `azd down` fra
   den mappen. Dette sletter prosjektets ressursgruppe og alt i den permanent,
   så ikke kjør kommandoen mot et delt prosjekt. Hvis du valgte
   et **eksisterende** prosjekt, `azd down` lar kommandoen prosjektet, ressursgruppen
   og eventuelle agenter du distribuerte, være på plass; slett dem du ikke lenger trenger
   separat (for eksempel i Foundry-portalen).
5. Hvis du opprettet en ressursgruppe bare for denne leksjonen, kan du slette den i
   Azure-portalen i stedet.

Se [Rydd opp i ressurser](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Feilsøking

| Symptom | Dette bør du kontrollere |
| --- | --- |
| Agenten avsluttes med en feil om manglende innstilling | Kopier `.env.example` til `.env` og fyll ut alle verdiene. |
| HTTP 401 eller 403 fra toolboxen | Logg på på nytt med `az login`og kontroller rollen din i prosjektet. Se [Autentiser agenten mot toolboxen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agenten starter, men har ingen verktøy | Kontroller `TOOLBOX_NAME` og at standardversjonen har verktøy. Se [Feilsøk tilkoblingen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Ingen godkjenningsforespørsel vises | Verktøyet er ikke merket som `require_approval=always` i versjonen agenten bruker. Kontroller versjonen, eller lås den til en bestemt versjon. |
| Godkjenningssvaret avvises | Kalleren sendte svaret i en ny samtale, eller lagring var deaktivert. Send det med `previous_response_id` og ikke sett `store` til `false`. |
| Kalleren avviser uten å spørre | Inndataene er ikke interaktive (sendt via pipe eller CI). Kjør kalleren i en terminal. |
| Andre problemer | Se [feilsøking i leksjon 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) og [Feilsøking](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Ikke ta med tilgangstokener i støtteforespørsler. |

## Kontroller forståelsen din

1. Et verktøy er merket som `require_approval=always`. Hva hindrer et ikke-godkjent kall?
   *Koden din: kalleren spør brukeren, og bare et uttrykkelig ja godkjenner kallet.
   Toolbox-endepunktet blokkerer ikke kallet.*
2. Kalleren kjører i CI uten en terminal. Hva skal godkjenningskontrollen gjøre?
   *Avvis kallet.*
3. Du opprettet versjon 3 av en toolbox, men agentene bruker fortsatt versjon 2. Hvorfor?
   *Versjon 3 er ikke forfremmet til standardversjon. Forfrem den, eller lås agentene til
   utviklerendepunktet for versjon 3.*
4. Når bør du aktivere verktøysøk? *Når en toolbox har mange verktøy (Learn
   anbefaler mer enn 10–15).*

## Oppsummering og neste steg

Du kjørte en agent som driftes og henter verktøyene sine fra en Foundry-toolbox, og du
la til en godkjenningskontroll i din egen kode fordi toolboxen ikke håndhever
`require_approval`. Du så også hvordan du kan låse versjoner, søke i store toolboxer
og logge på som en bruker. Husk å [rydde opp](#clean-up-when-you-finish),
og gå deretter tilbake til [Oversikt over avanserte emner](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->