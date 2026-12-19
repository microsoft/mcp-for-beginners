# Kald en model direkte

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, og
`azure-identity` **1.27.1**, fastlåst i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads,
og klargøring af cloudmiljø. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og klargør det [lokale testmiljø](../README.md#run-and-validate).
En modeludbyder leverer den tjeneste, der genererer modelsvar.
Responses API er den udbydergrænseflade, der bruges her til at anmode om generering.

## Læringsmål

- Vælg genereringsparametre til dataudtræk, forklaringer og brainstorming.
- Begræns inputstørrelse, outputstørrelse, latenstid og omkostninger.
- Integrér direkte med en udbyder i stedet for den forældede MCP Sampling.
- Adskil mål for reproducerbarhed fra garantier, som en modeltjeneste ikke giver.
- Hold menneskelig godkendelse og udbyderlegitimationsoplysninger uden for ikke-betroet modelinput.

## Arkitektur

Genereringsserveren [eksponerer](../../../../05-AdvancedTopics/samples/generation_server.py) et værktøj via den officielle MCP SDK. Den kalder en konfigureret `generate`
modeldeployment i Microsoft Foundry
via den OpenAI-kompatible Responses API. MCP transporterer
værktøjsanmodningen og resultatet; den vælger eller kører ikke modellen.

| Opgave | Reasoning-indsats | Maksimalt antal outputtokens |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Dette er forudindstillinger i applikationen, ikke MCP-felter eller universelt understøttede model
parametre. Dette eksempel bruger GPT-5's reasoning-indsats via Responses API;
vælg en deployment, der understøtter begge dele. Højere indsats kan øge latenstiden og
forbruget af reasoning-tokens. Grænsen `max_output_tokens` omfatter reasoning og
synligt output, så et svar kan være ufuldstændigt, hvis budgettet er for lille.
Ikke-understøttede parametre skal give en tydelig fejl; prøv ikke stiltiende igen med en anden
model, og fjern ikke begrænsningerne.

Reasoning-indsats styrer, hvor meget modellen ræsonnerer; det er ikke en
kontrol af tilfældighed og **garanterer ikke deterministisk output**. Ændringer i udbyderversionen,
infrastrukturen og ikke-deterministiske operationer kan ændre svarene.
Fastlås en deploymentversion, når det understøttes, registrér evalueringsinput og udbyderens
identifikatorer, og sammenlign kvalitetsmålinger i stedet for at love reproduktion
byte for byte.

## Kør med din deployment

Kald af den konfigurerede model kan medføre omkostninger; brug en autoriseret deployment
og et budget.

Fra `05-AdvancedTopics`, installér de fastlåste afhængigheder, log ind med
`az login`, og angiv endpointet og **det faktiske navn på din deployment**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Endpointet skal bruge HTTPS og slutte med `/openai/v1/`. `DefaultAzureCredential`
henter et token til Foundry-tjenesten; ingen API-nøgle eller brugeradgangstoken
placeres i et værktøjsargument. Tildel kun den nødvendige rolle til modelkald.
Kør denne stdio-proces fra en MCP-vært, eller konfigurér værten til at starte den.
Send ikke fritekstprompter med legitimationsoplysninger eller personoplysninger.

Serveren validerer inputlængden og opgaveenumværdien, videresender en eksplicit
deployment og en begrænset forudindstilling og afviser ufuldstændige eller tomme svar fra
udbyderen. Fejl fra udbyderen bliver til MCP-værktøjsfejl i stedet for et opdigtet
svar. Gennemgå fejlhåndterings- og genforsøgspolitikken, før du føjer automatiske genforsøg til
en betalingspligtig handling.

## Test uden adgang til cloudmiljøet

```powershell
python -m pytest tests\test_providers.py -q
```

Testene indsætter en mockudbyder og kontrollerer de faktiske SDK-anmodningsparametre,
håndteringen af ufuldstændige svar og videreformidlingen af fejl. De afprøver ikke
livegenerering i Foundry, som kræver en konfigureret deployment og legitimationsoplysninger.
Mocktest fastslår ikke regional tilgængelighed, modelunderstøttelse eller
livegodkendelse.

## Menneskelig kontrol

Genereringsindstillinger er ikke samtykke, og et modelkald er ikke gratis. Hold tre
hensyn adskilt:

| Hensyn | Hvor det gennemgås |
| --- | --- |
| **Omkostninger**: begræns tokens, latenstid, samtidighed og udgifter til udbyderen | [Skalering: grænser for udbyderomkostninger](../mcp-scaling/README.md) og forudindstillingerne ovenfor |
| **Samtykke**: godkend, før et værktøj sender beskeder, bruger penge eller ændrer data | [Sikkerhedspraksis: vurder en værktøjsanmodning](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Manglende input**: serveren har brug for en ikke-følsom værdi fra brugeren | [3.18-anmodninger med flere rundrejser](../../03-GettingStarted/18-multi-round-trip/README.md) |

Brug kun 3.18 til at indsamle manglende input. Serveren returnerer
`resultType: "input_required"` med en eliciteringsanmodning, og klienten
prøver det oprindelige kald igen med brugerens svar. Svaret er input, ikke en
godkendelse af at bruge penge, og det er ikke MCP Sampling: I denne lektion kaldes
modeludbyderen direkte.
Brug stderr eller OpenTelemetry til driftslogfiler; hvis du vedligeholder protokol
logning, skal du overholde kalders niveau for hver anmodning
`io.modelcontextprotocol/logLevel` og undlade at sende protokollogning uden det.

## Øvelse

Tilføj en testet forudindstilling til opsummering med et mindre outputbudget. Evaluér
den på de samme input som `explain`, mål latenstid og svarkvalitet, og
registrér deploymentversionen. Forklar, hvorfor ændring af reasoning-indsatsen ikke er en
garanti for korrekthed eller determinisme.

## Bemærkning om ældre funktionalitet

MCP Sampling er forældet i `2026-07-28`; nye implementeringer bør kalde
udbyderens API'er direkte. Ved vedligeholdelse af kompatibilitet skal samplinganmodninger
bruge MRTR i stedet for uopfordrede `sampling/createMessage` kald. Tilføj ikke en
samplingfunktion til eksemplet.

## Kontrollér, og opsummér

Garanterer indstillingen af reasoning-indsatsen til `none` det samme svar hver gang?
Nej. Deploymenten og udbyderen kan stadig give forskellige resultater. MCP transporterer
værktøjsanmodningen; den konfigurerede udbyder udfører genereringen og skal håndhæve
sine egne adgangs- og omkostningskontroller.

## Referencer

- [Forældede funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [OpenAI-kompatibelt Foundry-endpoint](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Hvad er det næste?

**Forrige:** [routing](../mcp-routing/README.md) ·
**Næste:** [skalering](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->