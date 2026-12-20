# Anslut Microsoft Foundry-agenter till aktuell MCP

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, och `openai` **3.44.0**, fastställda i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive konfiguration, nedladdningar,
och etablering av molnresurser. Slutför [modul 09](../../09-CaseStudy/README.md)
och [Entra-lektionen för steg 3](../mcp-security-entra/README.md). De offlinebaserade
testen kräver inget Foundry-projekt; den aktiva bryggan gör det.
Rollbaserad åtkomstkontroll (RBAC) ger behörigheter via tilldelade roller.

## Lärandemål

- Upptäck en riktig MCP-server och gör dess verktyg tillgängliga för en Foundry-agent.
- Konfigurera en projektendpunkt och en befintlig modelldistribution.
- Dirigera agentens funktionsanrop via en officiell, versionslåst MCP-klient.
- Kräv godkännande, bevara källdata och visa verktygsfel.
- Rensa konversationer och agentversioner som programmet har skapat.

## Varför använda en brygga på värdsidan

Det här exemplet använder **Foundry-funktionsverktyg tillsammans med den officiella MCP-klienten**
för att samordna verktyg, begära godkännande och hantera svar. Det
utgår inte från att en värdbaserad inbyggd MCP-anslutning stöder målversionen.

Den här [bryggan](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) skapar ett `PromptAgentDefinition` med
`FunctionTool` scheman som identifieras från MCP-servern. Den lokala värden kör
godkända funktionsanrop med `Client(..., mode="2026-07-28")`, och skickar sedan
`function_call_output` tillbaka objekten via Foundry Responses API. Tillåtelselistan
innehåller endast det skrivskyddade `route_query` verktyget.

Microsoft Foundry är produktnamnet; Python-paketet heter fortfarande
`azure-ai-projects`. `agents.create_version` och
`get_openai_client()`, inte trådar/körningar från det äldre Persistent Agents API.
Varje Responses-begäran innehåller en `AgentReference` som är låst till den skapade
versionen. Bryggan använder inte den förhandsversionsbaserade agentendpunkten och
byter inte obemärkt till den senaste versionen som skapats av en annan process.

## Brygga jämfört med Toolkit och Toolbox

Bryggan i den här lektionen är ett kursmönster, inte en Microsoft-produkt: värdens
kod tillhandahåller MCP-verktyg för en Foundry-agent som funktionsverktyg och godkänner varje
anrop. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
är annorlunda: en hanterad MCP-endpunkt i ett Foundry-projekt. Ett Toolbox-verktyg
som är markerat `require_approval=always` blockerar inte `tools/call`, så agentkoden
måste fortfarande fråga användaren först, vilket den här bryggan gör. Toolbox-kompatibilitet med
MCP 2026-07-28 **har inte testats**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) är
VS Code-tillägget. Jämför alla tre i
[Toolkit jämfört med Toolbox och brygga](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Kör bryggan

Att skapa en agent och anropa en modell kan medföra kostnader; använd ett behörigt
projekt med en budget.

Från `05-AdvancedTopics`, installera de versionslåsta kraven, logga in med
`az login`, och använd den slutpunkt som visas av **ditt** Foundry-projekt:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Ge din identitet de projekt- och modellbehörigheter som krävs. Tillgängligheten för modeller,
verktyg och regioner varierar; kontrollera detta i projektet i stället
för att förlita dig på en fast lista över regioner eller ett hårdkodat modellnamn.

Bryggan startar [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) som en
lokal underprocess via stdio. För varje begärt verktyg granskar du dess exakta argument
och skriver `yes` för att godkänna. All annan inmatning nekar åtgärden. Agenten
kan inte utöka tillåtelselistan. Loopen avslutas efter högst sex svar.

Verktygsresultat bevarar ett `source` fält för ursprungsinformation. En källetikett är inte
en extern hänvisning; när du använder webbsökning i stället ska du bevara webbadresser och datum
och verifiera påståenden oberoende. Verktygsutdata är inte en betrodd instruktion.

## Anteckningsböcker

Använd [Python-anteckningsboken](./mcp_support_python.ipynb) för att köra samma brygga.
Den [offlinebaserade anteckningsboken](./mcp_support_local.ipynb) övar på identifiering, verktyg,
resurser, uppmaningar och MRTR utan Azure-autentiseringsuppgifter.

Den lokala anteckningsboken lär ut anslutningen och gränsen för verktygsorkestrering
innan du anropar Foundry.

## Testa gränserna

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testerna instansierar aktuella Foundry SDK-modelltyper, simulerar molnklienten
och ansluter en riktig modern MCP-klient till lektionens server. De omfattar
godkännande och avslag, insändning av resultat, avvisning av okända verktyg och rensning.
Programmet tar endast bort konversationen och agentversionen som det självt skapade.
Fel förblir synliga, även fel vid rensning.

Offlinebaserade tester omfattar inte aktiv skapande av Foundry-agenter, modellkörning,
fakturering eller Entra-auktorisering; detta kräver konfigurerade resurser och
autentiseringsuppgifter. Testerna fastställer inte heller kompatibilitet med inbyggda värdbaserade MCP-adaptrar.
Ersätt inte bryggan
med ett värdbaserat MCP-verktyg förrän du har verifierat dess identifiering, versionsförhandling,
HTTP-routning, [begäranden med flera tur- och returomgångar](../mcp-protocol-features/README.md#mrtr)
(MRTR), och auktoriseringsbeteende. Med MRTR kan en server begära indata
innan klienten försöker utföra en åtgärd igen med svaret.

## Säkerhet vid distribution

För stdio hämtar du leverantörens autentiseringsuppgifter från miljön eller en hanterad
identitet. Skicka aldrig Foundry-token som en MCP-token. En fjärransluten MCP-resurs
behöver egna målgruppsbundna autentiseringsuppgifter, metadata för skyddade resurser och
auktoriseringskontroller; se [Entra ID](../mcp-security-entra/README.md).
Använd inte obegränsade anpassade Authorization-rubriker eller automatiska godkännanden som
genväg.

## Övning

Ersätt det tillåtna testverktyget med ett av de testade
[sökverktygen](../web-search-mcp/README.md). Bevara dess schema och källans
webbadresser, kräv godkännande och lägg till tester för nekade anrop och fel vid hastighetsbegränsning.
Kör molnövningen endast med ett behörigt projekt och en budget.

## Kontroll och sammanfattning

Körs ett verktyg automatiskt när modellen begär det? Nej. Bryggan kontrollerar
sin tillåtelselista och ber användaren godkänna de exakta argumenten. Den skickar ett
separat resultat tillbaka till Foundry och rensar upp resurserna som den skapade.

## Referenser

- [Funktionsanrop i Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry-promptagenter](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Nästa steg

**Föregående:** [webbsökning i realtid](../mcp-realtimesearch/README.md) ·
**Nästa:** [kontextteknik](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->