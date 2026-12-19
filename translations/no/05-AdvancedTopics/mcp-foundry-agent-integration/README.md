# Koble Microsoft Foundry-agenter til gjeldende MCP

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, og `openai` **3.44.0**, låst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger,
og klargjøring av skyressurser. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og [Entra-leksjonen for trinn 3](../mcp-security-entra/README.md). De frakoblede
testene krever ikke et Foundry-prosjekt; den aktive broen gjør det.
Rollebasert tilgangskontroll (RBAC) gir tillatelser gjennom tildelte roller.

## Læringsmål

- Oppdag en faktisk MCP-server og gjør verktøyene dens tilgjengelige for en Foundry-agent.
- Konfigurer et prosjekts endepunkt og en eksisterende modelldistribusjon.
- Ruter agentens funksjonskall gjennom en offisiell, versjonslåst MCP-klient.
- Krev godkjenning, bevar kildedata og vis verktøyfeil.
- Rydd opp i samtaler og agentversjoner som programmet har opprettet.

## Hvorfor bruke en bro på vertssiden

Dette eksemplet bruker **Foundry-funksjonsverktøy pluss den offisielle MCP-klienten**
til å orkestrere verktøy, be om godkjenning og håndtere svar. Det
forutsetter ikke at en vertsbasert, innebygd MCP-kobling støtter målversjonen.

Den [broen](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) oppretter en `PromptAgentDefinition` med
`FunctionTool` skjemaer som er oppdaget fra MCP-serveren. Den lokale verten kjører
godkjente funksjonskall ved hjelp av `Client(..., mode="2026-07-28")`, og sender deretter
`function_call_output` elementer tilbake via Foundry Responses API. Broens
tillatelsesliste inneholder bare det skrivebeskyttede `route_query` verktøyet.

Microsoft Foundry er produktnavnet; Python-pakken heter fortsatt
`azure-ai-projects`. Det installerte SDK-et bruker `agents.create_version` og
`get_openai_client()`, ikke tråder/og kjøringer fra det eldre Persistent Agents API-et.
Hver Responses-forespørsel inkluderer en `AgentReference` som er låst til den opprettede
versjonen. Broen bruker ikke det forhåndsvisningsbaserte agentendepunktet og bytter ikke i det skjulte
til den nyeste versjonen som er opprettet av en annen prosess.

## Bro kontra Toolkit kontra Toolbox

Broen i denne leksjonen er et mønster for kurs, ikke et Microsoft-produkt: vertskoden din
tilbyr MCP-verktøy til en Foundry-agent som funksjonsverktøy og godkjenner hvert
kall. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
er annerledes: et administrert MCP-endepunkt i et Foundry-prosjekt. Et Toolbox-verktøy
merket `require_approval=always` blokkerer ikke `tools/call`, så agentkoden
må fortsatt spørre brukeren først, slik denne broen gjør. Kompatibiliteten til Toolbox med
MCP 2026-07-28 **er ikke testet**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) er
VS Code-utvidelsen. Sammenlign alle tre i
[Toolkit kontra Toolbox kontra bro](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Kjør broen

Det kan påløpe kostnader når du oppretter en agent og kaller en modell; bruk et autorisert
prosjekt med et budsjett.

Fra `05-AdvancedTopics`installerer du de versjonslåste kravene, logger på med
`az login`og bruker endepunktet som vises i **Foundry-prosjektet** ditt:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Gi identiteten din de nødvendige prosjekt- og modellrettighetene. Tilgjengeligheten av modeller,
verktøy og regioner varierer. Kontroller dette i prosjektet i stedet for
å basere deg på en fast regionliste eller et hardkodet modellnavn.

Broen starter [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) som en
lokal stdio-underprosess. For hvert forespurte verktøy må du kontrollere de nøyaktige argumentene
og skrive `yes` for å godkjenne. All annen inndata avviser operasjonen. Agenten
kan ikke utvide tillatelseslisten. Løkken stopper etter maksimalt seks svar.

Verktøyresultater bevarer et `source` felt for proveniens. En kildemerking er ikke
en ekstern referanse; hvis du bruker nettsøk i stedet, må du bevare URL-er og datoer
og kontrollere påstander uavhengig. Verktøyutdata er ikke en klarert instruksjon.

## Notatbøker

Bruk [Python-notatboken](./mcp_support_python.ipynb) til å kjøre den samme broen.
Den [frakoblede notatboken](./mcp_support_local.ipynb) øver på oppdagelse, verktøy,
ressurser, ledetekster og MRTR uten Azure-legitimasjon.

Den lokale notatboken lærer deg om tilkoblingen og grensen for verktøyorkestrering
før du kaller Foundry.

## Test grenser

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testene oppretter instanser av gjeldende Foundry SDK-modelltyper, simulerer skyk klienten
og kobler en faktisk moderne MCP-klient til kursserveren. De dekker
godkjenning og avvisning, innsending av resultater, avvisning av ukjente verktøy og opprydding.
Programmet sletter bare samtalen og agentversjonen det selv opprettet.
Feil forblir synlige, også feil under opprydding.

De frakoblede testene prøver ikke ut oppretting av aktive Foundry-agenter, modellkall,
fakturering eller Entra-autorisasjon; dette krever konfigurerte ressurser og
legitimasjon. Testene fastslår heller ikke kompatibilitet med innebygde, vertsbaserte MCP-adaptere.
Ikke erstatt broen
med et vertsbasert MCP-verktøy før du har kontrollert oppdagelse, versjonsforhandling,
HTTP-ruting, [forespørsler med flere rundturer](../mcp-protocol-features/README.md#mrtr)
(MRTR), og autorisasjonsatferd. Med MRTR kan en server be om inndata
før klienten prøver en operasjon på nytt med svaret.

## Sikkerhet ved distribusjon

For stdio henter du leverandørlegitimasjon fra miljøet eller en administrert
identitet. Send aldri Foundry-tokenet som et MCP-token. En ekstern MCP-ressurs
trenger sin egen legitimasjon bundet til målgruppen, metadata for beskyttede ressurser og
autorisasjonskontroller; se [Entra ID](../mcp-security-entra/README.md).
Ikke bruk ubegrensede egendefinerte Authorization-hoder eller automatiske godkjenninger
som en snarvei.

## Oppgave

Erstatt det tillatte testverktøyet med ett av de testede
[søkeverktøyene](../web-search-mcp/README.md). Bevar skjemaet og kildens
URL-er, krev godkjenning, og legg til tester for avviste kall og feil ved hastighetsbegrensning.
Kjør skyøvelsen bare med et autorisert prosjekt og budsjett.

## Kontroller og oppsummer

Kjører en verktøyforespørsel fra en modell et verktøy automatisk? Nei. Broen kontrollerer
tillatelseslisten og ber brukeren godkjenne de nøyaktige argumentene. Den sender et
separat resultat tilbake til Foundry og rydder opp i ressursene den opprettet.

## Referanser

- [Funksjonskall i Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry-agentbaserte ledetekster](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Hva nå?

**Forrige:** [nettsøk i sanntid](../mcp-realtimesearch/README.md) ·
**Neste:** [kontekstkonstruksjon](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->