# Integrér MCP med AI-tjenester til virksomheder

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, og
`azure-ai-ml` **1.35.2**, fastlåst i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads
og klargøring af cloudressourcer. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
før du vender tilbage til denne lektion. Følg vejledningen til
[modulopsætning](../README.md#run-and-validate).
Rollebaseret adgangskontrol (RBAC) tildeler tilladelser via tildelte roller.
Microsoft Foundry leverer tjenester til udvikling af AI-applikationer. Azure
Machine Learning (Azure ML) leverer tjenester til administration af ML-job og -modeller.

## Læringsmål

- Kald en konfigureret Azure OpenAI/Foundry-model fra et MCP-værktøj.
- Forbind en Microsoft Foundry-agent til værktøjer via den officielle MCP-klient.
- Indsend en operatørkonfigureret Azure ML-pipeline, og eksponér modelmetadata.
- Hold cloudlegitimationsoplysninger og valg af ressourcer uden for modelstyrede input.

## Vælg et eksempel

Disse kildefiler bruger aktuelle SDK'er. Deres test bruger simulerede udbydere og
officielle MCP-klienter:

| Integration | Kilde | Grænse |
| --- | --- | --- |
| Direkte modelgenerering | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP-værktøjet kalder en konfigureret Responses API-udrulning |
| Foundry-agentorkestrering | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Værten knytter godkendte funktionskald til moderne MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Den lokale server eksponerer et gennemgået job og den præcise version af den registrerede model |

MCP transporterer anmodninger, skemaer og resultater. Modelinferens, agentens
samtaletilstand og ML-beregning forbliver tjenester uden for protokollen.
Hverken opdagelse eller en værktøjsannotering giver tilladelse til at bruge dem.

## Direkte opsætning af modeller og agenter

Følg vejledningen til [generering med direkte udbyder](../mcp-sampling/README.md) for
det OpenAI-kompatible slutpunkt og [Foundry-integrationen](../mcp-foundry-agent-integration/README.md)
for projektslutpunktet. Brug det faktiske udrulningsnavn fra din ressource,
ikke et modelnavn kopieret fra en vejledning. Slutpunkttyper kan ikke bruges i flæng.

`DefaultAzureCredential` bruger din godkendte udvikleridentitet eller en
administreret identitet for en udrulning. Tildel kun de roller, hver tjeneste kræver.
Modeltjenestens bearer-token er ikke et MCP-adgangstoken; send det ikke
videre til en anden ressource.

## Azure ML-konfiguration

ML-eksemplet accepterer ikke vilkårlige abonnementer, modeller, filsystemstier
eller eksekverbare job i værktøjets argumenter. Operatøren angiver:

| Variabel | Værdi |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Abonnementet, der indeholder arbejdsområdet |
| `AZURE_RESOURCE_GROUP` | Arbejdsområdets ressourcegruppe |
| `AZURE_ML_WORKSPACE` | Eksisterende arbejdsområde |
| `AZURE_ML_JOB_FILE` | Absolut sti til det gennemgåede job/pipeline-YAML |
| `AZURE_ML_MODEL_NAME` | Navnet på den eksisterende registrerede model |
| `AZURE_ML_MODEL_VERSION` | Den præcise version af den registrerede model |

Fra `05-AdvancedTopics`, med de fastlåste afhængigheder installeret og en
godkendt identitet:

```powershell
python samples\ml_server.py
```

Konfigurér din MCP-vært til at starte den pågældende stdio-kommando. `model_metadata` læser
den konfigurerede models identitet og version. `submit_pipeline` kalder
`MLClient.jobs.create_or_update` med jobbet indlæst af `load_job`; værktøjet
returnerer indsendelsens navn, ID og status i stedet for at hævde, at den er fuldført.
Den gennemgåede YAML skal henvise til godkendte beregningsressourcer, miljøer og input.

**Indsendelse af en pipeline er en sideeffekt og kan medføre omkostninger.** Kræv godkendelse fra værten
og Azure RBAC før udførelse. De destruktive/ikke-idempotente
annoteringer er tip, ikke en håndhævelsesmekanisme. Eksponér ikke denne lokale
proces som en fjern tjeneste uden godkendelse, og genforsøg ikke automatisk en
usikker indsendelse. Udrulning af et nyt online-modelslutpunkt er med vilje
en operatøropgave, ikke en sideeffekt, der skjules i modelopdagelsen.

## Validering og øvelse

```powershell
python -m pytest tests\test_providers.py -q
```

Testene bruger aktuelle SDK-modeltyper og simuleringer af betalte/cloudhandlinger.
De afprøver ikke live-generering i Foundry, oprettelse af agenter, indsendelse af Azure ML-job,
modeladgang eller udrulning. Test dette med legitimationsoplysninger og
klargjorte ressourcer; simuleret adfærd beviser ikke live-tilladelser eller model
tilgængelighed.

Vælg én integration, og kortlæg dens grænser for identitet, samtykke, dataopbevaring og
omkostninger. Afprøv fejl hos en udbyder og en afvist handling, før du kører
liveøvelsen. Gem returnerede job-ID'er, så en operatør kan inspicere eller
annullere arbejdet uden at indsende det igen.

## Kontrol og opsummering

Hvis `submit_pipeline` returnerer et job-ID, er træningen så fuldført? Nej. ID'et
bekræfter indsendelsen, ikke fuldførelsen; kontrollér jobstatus separat. Værten
skal godkende sideeffekten, og cloudlegitimationsoplysninger forbliver adskilt fra
MCP-godkendelse.

## Referencer

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Funktionskald i Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Understøttelse af Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Hvad er det næste?

**Forrige:** [Casestudie for modul 09](../../09-CaseStudy/README.md) ·
**Næste:** [multimodalt indhold](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->