# Kall en modell direkte

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, og
`azure-identity` **1.27.1**, låst i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skyressurser. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
En modelltilbyder leverer tjenesten som genererer modellsvar.
Responses API er grensesnittet til tilbyderen som brukes her til å be om generering.

## Læringsmål

- Velg genereringsparametere for uttrekk, forklaring og idémyldring.
- Begrens størrelsen på inndata og utdata, ventetid og kostnader.
- Integrer direkte med en tilbyder i stedet for den avviklede MCP Sampling-funksjonen.
- Skill mellom mål for reproduserbarhet og garantier en modelltjeneste ikke gir.
- Hold menneskelig godkjenning og tilbyderlegitimasjon utenfor upålitelige modelldata.

## Arkitektur

Genereringsserveren [genereringsserveren](../../../../05-AdvancedTopics/samples/generation_server.py) eksponerer et `generate`
verktøy gjennom den offisielle MCP SDK-en. Den kaller en konfigurert modellutrulling i Microsoft Foundry
via den OpenAI-kompatible Responses API-en. MCP transporterer
verktøyforespørselen og resultatet; den velger eller kjører ikke modellen.

| Oppgave | Resonneringsinnsats | Maksimalt antall utdata-tokener |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Dette er forhåndsinnstillinger i applikasjonen, ikke MCP-felter eller universelt støttede modell
parametere. Dette eksemplet bruker GPT-5-resonneringsinnsats via Responses API-en;
velg en utrulling som støtter begge deler. Høyere innsats kan øke ventetiden og
bruken av resonneringstokener. Grensen `max_output_tokens` omfatter resonnering og
synlige utdata, så et svar kan bli ufullstendig hvis budsjettet er for lite.
Parametere som ikke støttes, må feile synlig; ikke prøv på nytt i stillhet mot en annen
modell eller fjern kontroller.

Resonneringsinnsats styrer hvor mye modellen resonnerer; den er ikke en
kontroll for tilfeldighet og **garanterer ikke deterministiske utdata**. Versjon hos tilbyderen
Endringer, infrastruktur og ikke-deterministiske operasjoner kan endre svar.
Lås en versjon av utrullingen når det støttes, registrer evalueringsinndata og tilbyderens
identifikatorer, og sammenlign kvalitetsmålinger i stedet for å love identisk gjengivelse
byte for byte.

## Kjør med utrullingen din

Kall av den konfigurerte modellen kan medføre kostnader; bruk en autorisert utrulling
og et budsjett.

Fra `05-AdvancedTopics`, installer de låste avhengighetene, logg på med
`az login`og angi endepunktet og **det faktiske navnet på modellutrullingen din**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Endepunktet må bruke HTTPS og slutte på `/openai/v1/`. `DefaultAzureCredential`
henter et token for Foundry-tjenesten; ingen API-nøkkel eller brukertilgangstoken
legges inn som et verktøyargument. Tildel bare rollen som kreves for å kalle modellen.
Kjør denne stdio-prosessen fra en MCP-vert, eller konfigurer verten til å starte den.
Ikke send fritekstmeldinger som inneholder legitimasjon eller personopplysninger.

Serveren validerer inndatalengden og oppgave-enumverdien, videresender en eksplisitt
utrulling og en begrenset forhåndsinnstilling, og avviser ufullstendige eller tomme svar fra
tilbyderen. Feil hos tilbyderen blir MCP-verktøyfeil i stedet for et oppdiktet
svar. Gå gjennom feil- og prøve-på-nytt-policyen før du legger til automatiske nye forsøk for
en betalt operasjon.

## Test uten tilgang til skyen

```powershell
python -m pytest tests\test_providers.py -q
```

Testene bruker en injisert mock-tilbyder og kontrollerer de faktiske SDK-forespørselsparameterne,
håndtering av ufullstendige svar og videreformidling av feil. De tester ikke aktiv
generering i Foundry, som krever en konfigurert utrulling og legitimasjon.
Tester med mock fastslår ikke regional tilgjengelighet, modellstøtte eller
aktiv autorisering.

## Menneskelig kontroll

Genereringsinnstillinger er ikke samtykke, og et modellkall er ikke gratis. Hold tre
hensyn fra hverandre:

| Hensyn | Hvor det læres |
| --- | --- |
| **Kostnad**: begrens antall tokener, ventetid, samtidighet og utgifter hos tilbyderen | [Skalering: kostnadsgrenser hos tilbyderen](../mcp-scaling/README.md) og forhåndsinnstillingene ovenfor |
| **Samtykke**: godkjenn før et verktøy sender meldinger, bruker penger eller endrer data | [Sikkerhetspraksis: vurder en verktøyforespørsel](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Manglende inndata**: serveren trenger en ikke-sensitiv verdi fra brukeren | [3.18 forespørsler med flere rundreiser](../../03-GettingStarted/18-multi-round-trip/README.md) |

Bruk 3.18 bare til å hente inn manglende inndata. Serveren returnerer
`resultType: "input_required"` med en forespørsel om innhenting av informasjon, og klienten
prøver det opprinnelige kallet på nytt med brukerens svar. Dette svaret er inndata, ikke en
godkjenning av pengebruk, og det er ikke MCP Sampling: Denne leksjonen kaller
modelltilbyderen direkte.
Bruk stderr eller OpenTelemetry for driftslogger; hvis du vedlikeholder protokoll-
logging, respekter verdien anroperen angir per forespørsel for
`io.modelcontextprotocol/logLevel` og ikke send noen protokollogg uten den.

## Oppgave

Legg til en testet forhåndsinnstilling for oppsummering med et mindre utdatabudsjett. Evaluer
den med de samme inndataene som `explain`, mål ventetid og svarkvalitet, og
registrer versjonen av utrullingen. Forklar hvorfor endring av resonneringsinnsats ikke er en
garanti for korrekthet eller determinisme.

## Merknad om eldre funksjonalitet

MCP Sampling er avviklet i `2026-07-28`; nye implementasjoner bør kalle
tilbyderens API-er direkte. Ved vedlikehold av kompatibilitet skal forespørsler om sampling
bruke MRTR i stedet for uoppfordrede `sampling/createMessage` kall. Ikke legg til en
sampling-funksjon i eksemplet.

## Kontroller og oppsummer

Garanterer det å sette resonneringsinnsatsen til `none` det samme svaret hver gang?
Nei. Utrullingen og tilbyderen kan fortsatt gi varierende resultater. MCP formidler
verktøyforespørselen; den konfigurerte tilbyderen utfører genereringen og må håndheve
sine egne tilgangs- og kostnadskontroller.

## Referanser

- [Avviklede funksjoner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry-endepunkt som er OpenAI-kompatibelt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Hva er neste steg

**Forrige:** [ruting](../mcp-routing/README.md) ·
**Neste:** [skalering](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->