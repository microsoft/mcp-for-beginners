# Anropa en modell direkt

Den här lektionen är anpassad till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, och
`azure-identity` **1.27.1**, låsta i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar,
och molnprovisionering. Slutför [Modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
En modellleverantör tillhandahåller tjänsten som genererar modellsvar.
Responses API är leverantörsgränssnittet som används här för att begära generering.

## Lärandemål

- Välj genereringsparametrar för extraktion, förklaring och brainstorming.
- Begränsa storleken på indata och utdata, latensen och kostnaden.
- Integrera direkt med en leverantör i stället för att använda det föråldrade MCP Sampling.
- Skilj mål för reproducerbarhet från garantier som en modelltjänst inte ger.
- Håll mänskligt godkännande och leverantörens autentiseringsuppgifter utanför opålitlig modellindata.

## Arkitektur

Servern [för generering](../../../../05-AdvancedTopics/samples/generation_server.py) exponerar ett `generate`
verktyg genom det officiella MCP SDK. Det anropar en konfigurerad Microsoft Foundry
modelldistribution via OpenAI-kompatibla Responses API. MCP transporterar
verktygsbegäran och resultatet; det väljer inte och kör inte modellen.

| Uppgift | Resoneringsnivå | Maximalt antal utdatatoken |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Det här är förinställningar i applikationen, inte MCP-fält eller universellt stödda modell-
parametrar. Det här exemplet använder GPT-5:s resoneringsnivå via Responses API;
välj en distribution som stöder båda. Högre nivå kan öka latensen och
användningen av resonemangstoken. Gränsen `max_output_tokens` omfattar resonemang och
synlig utdata, så ett svar kan vara ofullständigt om budgeten är för liten.
Parametrar som inte stöds måste ge ett synligt fel; försök inte tyst igen mot en annan
modell eller ta bort begränsningar.

Resoneringsnivå styr hur mycket modellen resonerar; det är inte en slumpmässighets-
kontroll och **garanterar inte deterministisk utdata**. Leverantörsversion
ändringar, infrastruktur och icke-deterministiska åtgärder kan förändra svaren.
Lås en distributionsversion när det stöds, registrera utvärderingsindata och leverantörs-
identifierare och jämför kvalitetsmått i stället för att utlova reproducerbarhet
byte för byte.

## Kör med din distribution

Att anropa den konfigurerade modellen kan medföra kostnader; använd en behörig distribution
och en budget.

Från `05-AdvancedTopics`installerar du de versionslåsta beroendena och loggar in med
`az login`och anger slutpunkten och **det faktiska distributionsnamnet**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Slutpunkten måste använda HTTPS och sluta med `/openai/v1/`. `DefaultAzureCredential`
hämtar en token för Foundry-tjänsten; ingen API-nyckel eller användaråtkomsttoken
placeras i ett verktygsargument. Tilldela endast den nödvändiga rollen för modellinvokering.
Kör den här stdio-processen från en MCP-värd, eller konfigurera värden så att den startar processen.
Skicka inte fria prompter som innehåller autentiseringsuppgifter eller personuppgifter.

Servern validerar indatalängden och uppgiftens enum-värde, vidarebefordrar en uttrycklig
distribution och en begränsad förinställning och avvisar ofullständiga eller tomma leverantörs-
svar. Leverantörsfel blir MCP-verktygsfel i stället för ett fabricerat
svar. Granska fel- och återförsökspolicyn innan du lägger till automatiska återförsök för
en avgiftsbelagd åtgärd.

## Testa utan molnåtkomst

```powershell
python -m pytest tests\test_providers.py -q
```

Testerna injicerar en mockleverantör och verifierar de faktiska SDK-begäransparametrarna,
hanteringen av ofullständiga svar och felpropageringen. De testar inte live-
generering i Foundry, vilket kräver en konfigurerad distribution och autentiseringsuppgifter.
Mockade tester fastställer inte regional tillgänglighet, modellstöd eller aktiv
auktorisering.

## Mänsklig kontroll

Genereringsinställningar är inte samtycke, och ett modellanrop är inte gratis. Håll isär tre
frågor:

| Fråga | Var det tas upp |
| --- | --- |
| **Kostnad**: begränsa token, latens, samtidighet och utgifter hos leverantören | [Skalning: kostnadsgränser hos leverantören](../mcp-scaling/README.md) och förinställningarna ovan |
| **Samtycke**: godkänn innan ett verktyg skickar meddelanden, spenderar pengar eller ändrar data | [Säkerhetspraxis: bedöm en verktygsbegäran](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Saknad indata**: servern behöver ett icke-känsligt värde från användaren | [3.18 begäranden med flera rundresor](../../03-GettingStarted/18-multi-round-trip/README.md) |

Använd 3.18 endast för att samla in saknad indata. Servern returnerar
`resultType: "input_required"` med en begäran om elicitering, och klienten
försöker det ursprungliga anropet igen med användarens svar. Svaret är indata, inte ett
godkännande att spendera pengar, och det är inte MCP Sampling: den här lektionen anropar modell-
leverantören direkt.
Använd stderr eller OpenTelemetry för driftloggar; om du underhåller protokoll
loggning, respektera anroparens inställning per begäran för
`io.modelcontextprotocol/logLevel` och generera ingen protokollogg utan den.

## Övning

Lägg till en testad förinställning för sammanfattning med en mindre utdatatokenbudget. Utvärdera
den med samma indata som `explain`och mät latens och svarskvalitet, samt
registrera distributionsversionen. Förklara varför en ändring av resoneringsnivån inte är en
garanti för korrekthet eller determinism.

## Äldre information

MCP Sampling är föråldrat i `2026-07-28`; nya implementationer bör anropa
leverantörs-API:er direkt. Vid underhåll av kompatibilitet ska begäranden om sampling
använda MRTR i stället för oombedda `sampling/createMessage` anrop. Lägg inte till en
sampling-funktion i exemplet.

## Kontroll och sammanfattning

Garanterar inställning av resoneringsnivån till `none` samma svar varje gång?
Nej. Distributionen och leverantören kan fortfarande ge variation. MCP förmedlar
verktygsbegäran; den konfigurerade leverantören utför genereringen och måste upprätthålla
sina egna åtkomst- och kostnadskontroller.

## Referenser

- [Föråldrade funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI-kompatibel slutpunkt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Nästa steg

**Föregående:** [routning](../mcp-routing/README.md) ·
**Nästa:** [skalning](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->