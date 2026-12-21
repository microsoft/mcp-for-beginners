# Integrera MCP med AI-tjänster för företag

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, och
`azure-ai-ml` **1.35.2**, som är fastlåst i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar
och molnprovisionering. Slutför [modul 09](../../09-CaseStudy/README.md)
innan du återgår till den här lektionen. Följ anvisningarna för
[modulens installation](../README.md#run-and-validate).
Rollbaserad åtkomstkontroll (RBAC) ger behörigheter via tilldelade roller.
Microsoft Foundry tillhandahåller tjänster för att skapa AI-program. Azure
Machine Learning (Azure ML) tillhandahåller tjänster för hantering av ML-jobb och modeller.

## Lärandemål

- Anropa en konfigurerad Azure OpenAI/Foundry-modell från ett MCP-verktyg.
- Anslut en Microsoft Foundry-agent till verktyg via den officiella MCP-klienten.
- Skicka in en operatörskonfigurerad Azure ML-pipeline och exponera modellmetadata.
- Håll molnautentiseringsuppgifter och resursval utanför modellstyrda indata.

## Välj ett exempel

De här källfilerna använder aktuella SDK:er. Testerna använder simulerade leverantörer och
officiella MCP-klienter:

| Integration | Källa | Gräns |
| --- | --- | --- |
| Direkt modellgenerering | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP-verktyget anropar en konfigurerad Responses API-distribution |
| Orkestrering av Foundry-agent | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Värden mappar godkända funktionsanrop till modern MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Den lokala servern exponerar ett granskat jobb och en exakt registrerad modellversion |

MCP transporterar förfrågningar, scheman och resultat. Modellinferens, agentens
konversationstillstånd och ML-beräkningar förblir tjänster utanför protokollet.
Varken identifiering eller en verktygsanteckning ger behörighet att använda dem.

## Direkt konfiguration av modell och agent

Följ anvisningarna för [generering via direkt leverantör](../mcp-sampling/README.md) för
den OpenAI-kompatibla slutpunkten och [Foundry-integrationen](../mcp-foundry-agent-integration/README.md)
för projektets slutpunkt. Använd det faktiska distributionsnamnet från din resurs,
inte ett modellnamn hämtat från en handledning. Slutpunktstyper kan inte bytas ut mot varandra.

`DefaultAzureCredential` använder din auktoriserade utvecklaridentitet eller en hanterad identitet för
distributionen. Tilldela endast de roller som varje tjänst kräver.
Modelltjänstens bearer-token är inte en MCP-åtkomsttoken; skicka den inte
vidare till en annan resurs.

## Konfiguration av Azure ML

ML-exemplet godtar inga godtyckliga prenumerationer, modeller, filsökvägar
eller körbara jobb i sina verktygsargument. Operatören anger:

| Variabel | Värde |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Prenumerationen som innehåller arbetsytan |
| `AZURE_RESOURCE_GROUP` | Resursgruppen för arbetsytan |
| `AZURE_ML_WORKSPACE` | Befintlig arbetsyta |
| `AZURE_ML_JOB_FILE` | Absolut sökväg till granskat jobb/pipeline-YAML |
| `AZURE_ML_MODEL_NAME` | Befintligt registrerat modellnamn |
| `AZURE_ML_MODEL_VERSION` | Exakt version av den registrerade modellen |

Från `05-AdvancedTopics`, med de fastlåsta beroendena installerade och en
auktoriserad identitet:

```powershell
python samples\ml_server.py
```

Konfigurera din MCP-värd så att den startar det stdio-kommandot. `model_metadata` läser
den konfigurerade modellens identitet och version. `submit_pipeline` anropar
`MLClient.jobs.create_or_update` med jobbet som lästs in av `load_job`; verktyget
returnerar inskickningens namn, ID och status i stället för att hävda att den är slutförd.
Den granskade YAML-filen måste hänvisa till auktoriserade beräkningsresurser, miljöer och indata.

**Att skicka in en pipeline är en sidoeffekt och kan medföra kostnader.** Kräv godkännande från värden
och Azure RBAC före körning. De destruktiva/icke-idempotenta
anteckningarna är ledtrådar, inte en mekanism för åtkomstkontroll. Exponera inte den här lokala
processen som en fjärrtjänst utan autentisering och gör inte automatiska omförsök vid en
osäker inskickning. Att distribuera en ny onlinemodellslutpunkt är avsiktligt
en operatörsuppgift, inte en sidoeffekt som döljs i modellidentifieringen.

## Validering och övning

```powershell
python -m pytest tests\test_providers.py -q
```

Testerna använder aktuella SDK-modelltyper och simuleringar av avgiftsbelagda/molnåtgärder.
De testar inte livegenerering i Foundry, skapande av agenter, inskickning till Azure ML,
modellåtkomst eller distribution. Testa detta med autentiseringsuppgifter och
etablerade resurser; simulerat beteende bevisar inte att behörigheter fungerar eller att modellen
är tillgänglig.

Välj en integration och kartlägg dess gränser för identitet, samtycke, datalagring och
kostnader. Testa ett leverantörsfel och en nekad åtgärd innan du kör
övningen live. Spara returnerade jobb-ID:n så att en operatör kan granska eller
avbryta arbetet utan att skicka in det igen.

## Kontroll och sammanfattning

Om `submit_pipeline` returnerar ett jobb-ID, är träningen då slutförd? Nej. ID:t
bekräftar att jobbet har skickats in, inte att det är slutfört; kontrollera jobbstatus separat. Värden
måste godkänna sidoeffekten, och molnens autentiseringsuppgifter förblir separata från
MCP-auktoriseringen.

## Referenser

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Funktionsanrop i Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Stöd för Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Vad händer härnäst

**Föregående:** [Fallstudie för modul 09](../../09-CaseStudy/README.md) ·
**Nästa:** [multimodalt innehåll](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->