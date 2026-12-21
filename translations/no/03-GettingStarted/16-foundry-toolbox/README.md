# Hva er Foundry Toolbox?

**Valgfritt – skyen er påkrevd.** Denne leksjonen er utenfor det gratis nybegynnersporet.

**Nivå:** Middels; valgfritt. **Planlagt tidsbruk:** 15 minutter for de
praktiske trinnene hvis du allerede har en verktøykasse, 30–45 minutter inkludert
lesingen. **Forutsetning:** [Opprett en klient](../02-client/README.md),
[Inspiser og feilsøk en server](../13-mcp-inspector/README.md), og
[Toolkit vs. Toolbox vs. bro](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Valgfritt forløp:** Etter [Inspiser og feilsøk en server](../13-mcp-inspector/README.md);
går du tilbake til [læringsforløpet](../README.md#your-learning-path).

> [!WARNING]
> **Krever Azure (betalte ressurser).** Du trenger et Azure-abonnement, et
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> prosjekt med en verktøykasse og en distribuert modell. Disse ressursene kan koste penger
> så lenge de finnes. Hopp over denne leksjonen hvis du følger det gratis nybegynnersporet;
> ingenting senere i kurset er avhengig av den.

<!-- Separate callouts. -->

> Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold om vertsbasert endepunkt:** Dette målet gjelder den lokale koden og
verktøyene i dette kurset, ikke Microsofts vertsbaserte tjeneste. Denne leksjonen bekrefter ikke hvilken MCP-
revisjon det vertsbaserte Foundry Toolbox-endepunktet bruker, og kurset har ikke
testet dette endepunktet opp mot `2026-07-28`. Før du baserer deg på en bestemt `2026-07-28`
virkemåte, bør du sjekke
[Foundry Toolbox-dokumentasjonen](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
og protokollversjonen klienten din faktisk forhandler fram;
[skriptet i trinn 3](#step-3-list-tools-with-python) skriver den ut. Følg framdriften i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Rydd opp når du er ferdig

Denne leksjonen leser bare fra en verktøykasse, så den oppretter ingen ressurser. Hvis du
opprettet en verktøykasse eller et prosjekt bare for denne leksjonen, sletter du det etterpå slik at du
slutter å betale for det:

1. Fjern tilgangstokenet fra skallet (se [trinn 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` i PowerShell, eller `unset TOKEN` i bash.
2. Slett verktøykassen med
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 eller nyere med `microsoft.foundry` utvidelsen), eller slett den
   fra fanen Toolboxes i Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Når du har slettet en verktøykasse, slutter endepunktet å fungere.
3. Hvis du opprettet en ressursgruppe bare for denne leksjonen, sletter du ressursgruppen
   i Azure-portalen, eller kjører `azd down` fra prosjektmappen som
   opprettet den. `azd down` sletter alt i denne ressursgruppen
   permanent, så ikke kjør den mot et delt eller eksisterende prosjekt. Se
   [Rydd opp i ressurser](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Dette lærer du

Når du er ferdig med denne leksjonen, kan du:

- Forklare hva en Foundry-verktøykasse er, og hvilke verktøytyper den kan samle.
- Beskrive hvordan agenter kobler seg til en verktøykasse.
- Logge på med Microsoft Entra ID og liste opp verktøyene i en verktøykasse med MCP Inspector
  og en Python MCP-klient.
- Forklare hvorfor `require_approval=always` ikke stopper et verktøykall på egen hånd.

## Toolkit, Toolbox og bro er forskjellige ting

**Foundry Toolkit** er en VS Code-utvidelse. **Foundry Toolbox** er et administrert
MCP-endepunkt i et Foundry-prosjekt; det er dette denne leksjonen handler om.
**MCP-broen** i [leksjon 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
er et mønster i kurset der din egen kode sender MCP-verktøy videre til en agent. Se
den [sammenligningstabellen](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) og
ordlisten [ordlisten](../../00-Introduction/glossary.md#foundry-toolbox).

## Hva er en verktøykasse?

En [verktøykasse](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
er et utvalg verktøy som Foundry gjør tilgjengelig gjennom **ett MCP-kompatibelt
endepunkt**. Du bygger den én gang i et Foundry-prosjekt, og alle agenter eller MCP-klienter
med tilgang kan finne og bruke verktøyene. Påloggingsinformasjonen for hvert verktøy ligger
i prosjektforbindelsene, ikke i agentkoden din.

Hver endring i en verktøykasse oppretter en uforanderlig **versjon**. Den første versjonen
blir standardversjonen `default_version`; senere versjoner må gjøres aktive før agentene
ser dem.

### Verktøytyper som en verktøykasse kan samle

Ifølge listen over [støttede verktøy](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
kan én verktøykasse kombinere:

- [MCP-servere](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  inkludert [administrerte MCP-servere drevet av koblingsnavneområder](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Forhåndsversjon**)
- [OpenAPI-verktøy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-til-agent (A2A) verktøy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Nettsøk](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), kodefortolker, filsøk, nettleser
  automatisering, Fabric IQ, Work IQ og påminnelsesverktøyet
- [Verktøysøk](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  som legger til `tool_search` og `call_tool` hjelpere for store verktøykasser
- [Ferdigheter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Forhåndsversjon**)

Enkelte agentverktøy kan ikke legges i en verktøykasse, blant annet
[funksjonskall](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Ikke alle verktøytyper er tilgjengelige i alle områder eller med alle modeller.

## Slik kobler en verktøykasse seg til agenter

Verktøykassen er en MCP-server som nås via Streamable HTTP. Kallere sender et
Microsoft Entra-bærertoken for omfanget `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstalternativ:* en agent eller MCP-klient sender MCP-forespørsler med et Entra-
token til ett verktøykasseendepunkt. Verktøykassen videresender hvert kall til den tilhørende
MCP-serveren, OpenAPI-verktøyet, A2A-agenten eller det innebygde verktøyet ved hjelp av påloggingsinformasjonen
som er lagret i prosjektforbindelsene.

Vanlige måter å koble til på:

- **Vertsbaserte agenter** med de Microsoft-vedlikeholdte
  [Python- og .NET-integrasjonene](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (se [vertsbaserte agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** med [Bruk Foundry Toolbox med LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Enhver MCP-klient**, for eksempel MCP Inspector eller Python-klienten i denne
  leksjonen, for å kontrollere hvilke verktøy en verktøykasse viser.

En verktøykasse har to [endepunktmønstre](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rolle | Endepunkt | Brukes til |
| --- | --- | --- |
| Forbruker | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Kobler til agenter; viser alltid `default_version` |
| Utvikler | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Test en bestemt versjon før du gjør den aktiv |

`{project_endpoint}` ser slik ut
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Det er agentens ansvar å innhente godkjenning

En verktøykasse kan merke et verktøy `require_approval=always`. Endepunktet **vil ikke
blokkere** `tools/call` for det verktøyet: En agent kan fortsatt kalle det uten at noen blir
spurt. Agentens egen kode må vise brukeren verktøynavnet og
argumentene, vente på et ja og først deretter utføre kallet. En systemforespørsel alene
håndhever ikke dette. Se
[Håndhev godkjenning av verktøy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
veiledningen om godkjenning i [Legg til en LLM i klienten](../03-llm-client/README.md),
og den typede`yes` godkjenningen i
[leksjon 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Å liste opp verktøy kjører dem ikke. Eksemplene i denne leksjonen lister bare opp verktøy.

## Før du begynner

Du trenger:

- Et eksisterende Foundry-prosjekt som allerede har en verktøykasse. Følg
  [Opprett og administrer en verktøykasse](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  eller [hurtigstarten for verktøykasser](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Rollen **Foundry User** i prosjektet
  ([forutsetninger](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  logget på `az login` i tenanten som eier prosjektet.
- Node.js 26.14.0 LTS for MCP Inspector og Python 3.13 for Python-klienten.

### Hent verktøykasseendepunktet

Bruk **forbruker** endepunktet. Velg ett av følgende:

- I VS Code velger du **Foundry Toolkit** på aktivitetslinjen. Under
  **Mine ressurser**, utvider du prosjektet og deretter **Verktøy**. På fanen **Toolboxes**
  kopierer du verdien i kolonnen **Endepunkt-URL** .
- Eller kjør `azd ai toolbox show <toolbox-name>` og bygg URL-en ut fra
  forbrukermønsteret ovenfor.

Lagre den i en miljøvariabel. I PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

I bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Trinn 1: Logg på og hent et token

Inspector trenger et bærertoken. Hent et kortlivet Entra-token for Foundry, og
lagre det i en miljøvariabel. Ikke legg et token i URL-en.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Behandle tokenet som et passord. Ikke skriv det ut, del det eller sjekk det inn i versjonskontroll.
> Token som skrives inn på kommandolinjen, kan havne i skallhistorikken eller i
> prosesslistene, så fjern variabelen når du er ferdig (se
> [Rydd opp](#clean-up-when-you-finish)).

## Trinn 2: List opp verktøy med MCP Inspector

Kjør den fastlåste Inspector CLI-versjonen mot verktøykassen. Den sender `tools/list` og
skriver ut resultatet.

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

Hvert verktøy i resultatet har et `name`, et `description`, en `inputSchema`og
for verktøy i verktøykassen, en `_meta.tool_configuration.require_approval` verdi. Inspector
sladder sensitive headere når de skrives ut. Du finner flere Inspector-alternativer under
Se [Inspiser og feilsøk en server](../13-mcp-inspector/README.md).

## Trinn 3: List opp verktøy med Python

Skriptet [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) logger på med
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
som gjenbruker `az login` økten din. Det kobler seg til verktøykassen, lister opp alle
verktøyene og skriver ut navnet, godkjenningsinnstillingen og beskrivelsen for hvert verktøy. Det
kaller aldri et verktøy og skriver aldri ut tokenet.

Fra `16-foundry-toolbox/python` mappen:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skriptet leser `TOOLBOX_ENDPOINT` fra miljøet. Du kan i stedet kopiere
`.env.example` til `.env` og lime inn endepunktet der; `.env` ignoreres av
Git. Hvis variabelen mangler, stopper skriptet før det logger på.

Kjernen i skriptet sender tokenet som en header og ber om verktøyene:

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

`mode="auto"` lar klienten falle tilbake til det eldre tilkoblingshåndtrykket når
en server trenger det. Skriptet skriver ut protokollversjonen klienten faktisk
forhandlet fram, slik at du kan se hva verktøykassen brukte.

Eksempel på utdata (kun ment som illustrasjon; verktøynavnene, versjonen og beskrivelsene dine
vil være annerledes):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Hvis `send_email` ble brukt av en agent, måtte agentkoden spørre
brukeren før verktøyet ble kalt.

## Andre språk

Microsoft vedlikeholder integrasjoner for verktøykasser kun for **Python og .NET** så denne
leksjonen inneholder ikke eksempler for TypeScript, Java eller Rust. For å kalle en verktøykasse fra
et annet språk bruker du en vanlig MCP Streamable HTTP-klient, henter ditt eget
Entra-token for `https://ai.azure.com/.default`og implementerer selv kjøretidskontrakten for vertsbaserte agenter
selv
([Bruk en verktøykasse med en vertsbasert agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Eksempler for andre språk er planlagt når dette kan vises uten
egen påloggingskode.

## Feilsøking

| Symptom | Hva du bør kontrollere |
| --- | --- |
| HTTP 401 | Tokenet er utløpt eller brukte feil omfang. Hent et nytt token for `https://ai.azure.com/.default`. |
| HTTP 403 | Det er to tilgangskontroller: identiteten din når den kaller verktøykassen, og verktøykassen når den kaller hvert nedstrømsverktøy. Kontroller prosjektet, versjonen og rollen din først; se [Autentisering for Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Ingen verktøy, eller færre enn forventet | Kontroller navnet på verktøykassen og at standardversjonen inneholder verktøyene. For MCP-, A2A- eller OpenAPI-verktøy kontrollerer du tilkoblingene og tillatelsene deres. Innebygde verktøy kan fortsatt være under klargjøring; vent noen sekunder og prøv igjen. |
| Verktøyene i en ny versjon vises ikke | Konsumentendepunktet viser bare standardversjonen. [Publiser versjonen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), eller test den med utviklerendepunktet. |
| Noe annet | Følg [Feilsøk](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) og [Diagnostiser feil ved oppdagelse](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Ta aldri med token i støtteforespørsler. |

## Sjekk hva du har forstått

1. Hvilket er det administrerte MCP-endepunktet: Foundry Toolkit eller Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit er VS Code-utvidelsen.*
2. Et verktøy er merket `require_approval=always`. Vil verktøykassen avvise et
   `tools/call` som ingen har godkjent? *Nei. Koden til agenten må først spørre brukeren
   først.*
3. Hvorfor bruke konsumentendepunktet i agenter? *Det viser alltid standard
   versjonen, så du kan publisere en ny versjon uten å endre agentkoden.*

## Oppsummering og neste steg

En Foundry-verktøykasse samler mange typer verktøy bak ett MCP-endepunkt, der du er logget på
med Microsoft Entra ID. Du viste verktøyene med Inspector og Python
uten å kjøre noen av dem. Husk å [rydde opp](#clean-up-when-you-finish),
og deretter gå tilbake til [læringsløypen](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->