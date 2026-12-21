# Forbind Microsoft Foundry-agenter til den aktuelle MCP-specifikation

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, og `openai` **3.44.0**, fastlåst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, uden opsætning, downloads
og klargøring af cloudressourcer. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og [Entra-lektionen på trin 3](../mcp-security-entra/README.md). De offline
tests kræver ikke et Foundry-projekt; den aktive bro gør.
Rollebaseret adgangskontrol (RBAC) giver tilladelser gennem tildelte roller.

## Læringsmål

- Find en rigtig MCP-server, og gør dens værktøjer tilgængelige for en Foundry-agent.
- Konfigurer et projektslutpunkt og en eksisterende modelinstallation.
- Send agentens funktionskald gennem en officiel, versionsfastlåst MCP-klient.
- Kræv godkendelse, bevar kildedata, og vis værktøjsfejl.
- Ryd op i samtaler og agentversioner, som programmet har oprettet.

## Hvorfor bruge en bro på værten

Dette eksempel bruger **Foundry-funktionsværktøjer plus den officielle MCP-klient**
til at orkestrere værktøjer, anmode om godkendelse og håndtere svar. Det
går ikke ud fra, at en hostet, indbygget MCP-forbindelse understøtter målrevisionen.

Denne [bro](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) opretter en `PromptAgentDefinition` med
`FunctionTool` skemaer, der er fundet på MCP-serveren. Den lokale vært udfører
godkendte funktionskald ved hjælp af `Client(..., mode="2026-07-28")`, og sender derefter
`function_call_output` elementer tilbage via Foundry Responses API. Broens
tilladelsesliste indeholder kun det skrivebeskyttede `route_query` værktøj.

Microsoft Foundry er produktnavnet; Python-pakken hedder stadig
`azure-ai-projects`. Det installerede SDK bruger `agents.create_version` og
`get_openai_client()`, ikke tråde/og kørsler fra den ældre Persistent Agents API.
Hver Responses-anmodning indeholder en `AgentReference` fastlåst til den oprettede
version. Broen bruger ikke det forhåndsvisningsbaserede agent-slutpunkt eller
skifter stiltiende til den nyeste version, som en anden proces har oprettet.

## Bro vs. Toolkit vs. Toolbox

Denne lektions bro er et kursusmønster, ikke et Microsoft-produkt: din værts
kode stiller MCP-værktøjer til rådighed for en Foundry-agent som funktionsværktøjer og godkender hvert
kald. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
er noget andet: et administreret MCP-slutpunkt i et Foundry-projekt. Et Toolbox-værktøj
markeret `require_approval=always` blokerer ikke `tools/call`, så agentkoden
skal stadig spørge brugeren først, sådan som denne bro gør. Toolbox' kompatibilitet med
MCP 2026-07-28 **er ikke blevet testet**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) er
VS Code-udvidelsen. Sammenlign alle tre i
[Toolkit vs. Toolbox vs. bro](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Kør broen

Oprettelse af en agent og brug af en model kan medføre omkostninger; brug et godkendt
projekt med et budget.

Fra `05-AdvancedTopics`, installér de fastlåste krav, log ind med
`az login`, og brug det slutpunkt, der vises i **dit** Foundry-projekt:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Giv din identitet de nødvendige projekt- og modeltilladelser. Model-,
værktøjs- og regional tilgængelighed varierer; kontrollér det i dit projekt i stedet
for at stole på en fast liste over regioner eller et hårdkodet modelnavn.

Broen starter [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) som en
lokal stdio-underproces. For hvert anmodet værktøj skal du kontrollere dets præcise argumenter
og skrive `yes` for at godkende. Ethvert andet input afviser handlingen. Agenten
kan ikke udvide tilladelseslisten. Løkken stopper efter højst seks svar.

Værktøjsresultater bevarer et `source` felt til proveniens. En kildemærkat er ikke
en ekstern kildehenvisning; hvis du i stedet bruger websøgning, skal du bevare URL'er og datoer
og kontrollere påstande uafhængigt. Værktøjsoutput er ikke en betroet instruktion.

## Notesbøger

Brug [Python-notesbogen](./mcp_support_python.ipynb) til at køre den samme bro.
Den [offline-notesbog](./mcp_support_local.ipynb) indeholder øvelser i discovery, værktøjer,
ressourcer, prompts og MRTR uden Azure-legitimationsoplysninger.

Den lokale notesbog lærer dig om forbindelsen og grænsen for værktøjsorkestrering,
før du kalder Foundry.

## Test grænserne

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testene instantiérer aktuelle Foundry SDK-modeltyper, simulerer cloudklienten
og opretter forbindelse mellem en faktisk moderne MCP-klient og lektionsserveren. De tester
godkendelse og afvisning, indsendelse af resultater, afvisning af ukendte værktøjer og oprydning.
Programmet sletter kun den samtale og agentversion, det selv har oprettet.
Fejl forbliver synlige, også fejl under oprydning.

Offline-testene afprøver ikke oprettelse af aktive Foundry-agenter, modelkald,
fakturering eller Entra-godkendelse; det kræver konfigurerede ressourcer og
legitimationsoplysninger. Testene fastslår heller ikke kompatibiliteten med indbyggede hostede MCP-adaptere.
Erstat ikke broen
med et hostet MCP-værktøj, før du har kontrolleret dets discovery, versionsforhandling,
HTTP-routing, [anmodninger med flere tur-retur-runder](../mcp-protocol-features/README.md#mrtr)
(MRTR). En MRTR lader en server anmode om input,
før klienten forsøger handlingen igen med svaret.

## Sikkerhed ved udrulning

Ved stdio skal du hente udbyderens legitimationsoplysninger fra miljøet eller en administreret
identitet. Send aldrig Foundry-tokenet som et MCP-token. En ekstern MCP-ressource
skal have sine egne legitimationsoplysninger, der er bundet til målgruppen, metadata for beskyttede ressourcer og
godkendelseskontroller; se [Entra ID](../mcp-security-entra/README.md).
Brug ikke ubegrænsede brugerdefinerede Authorization-headere eller automatiske godkendelser som
en genvej.

## Øvelse

Erstat fixture-værktøjet på tilladelseslisten med et af de testede
[søgeværktøjer](../web-search-mcp/README.md). Bevar dets skema og kilde-
URL'er, kræv godkendelse, og tilføj tests for afviste kald og fejl ved hastighedsbegrænsning.
Kør cloudøvelsen kun med et godkendt projekt og budget.

## Kontrollér og opsummér

Kører en models værktøjsanmodning automatisk et værktøj? Nej. Broen kontrollerer
dens tilladelsesliste og beder brugeren om at godkende de præcise argumenter. Den sender et
separat resultat tilbage til Foundry og rydder op i de ressourcer, den har oprettet.

## Referencer

- [Funktionskald i Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry-promptagenter](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Hvad nu?

**Forrige:** [websøgning i realtid](../mcp-realtimesearch/README.md) ·
**Næste:** [kontekstudvikling](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->