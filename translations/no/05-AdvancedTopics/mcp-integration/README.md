# Integrer MCP med AI-tjenester for virksomheter

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, og
`azure-ai-ml` **1.35.2**, angitt i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skyressurser. Fullfør [Modul 09](../../09-CaseStudy/README.md)
før du går tilbake til denne leksjonen. Følg
[moduloppsettet](../README.md#run-and-validate).
Rollebasert tilgangskontroll (RBAC) gir tillatelser gjennom tildelte roller.
Microsoft Foundry tilbyr tjenester for å bygge AI-applikasjoner. Azure
Machine Learning (Azure ML) tilbyr tjenester for å administrere ML-jobber og modeller.

## Læringsmål

- Kall opp en konfigurert Azure OpenAI/Foundry-modell fra et MCP-verktøy.
- Koble en Microsoft Foundry-agent til verktøy gjennom den offisielle MCP-klienten.
- Send inn en operatørkonfigurert Azure ML-pipeline, og eksponer metadata for modellen.
- Hold skylegitimasjon og valg av ressurser utenfor modellstyrte inndata.

## Velg et eksempel

Disse kildefilene bruker gjeldende SDK-er. Testene deres bruker simulerte leverandører og
offisielle MCP-klienter:

| Integrasjon | Kilde | Avgrensning |
| --- | --- | --- |
| Direkte modellgenerering | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP-verktøyet kaller opp en konfigurert Responses API-distribusjon |
| Orkestrering av Foundry-agent | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Verten kobler godkjente funksjonskall til moderne MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Lokal server eksponerer en gjennomgått jobb og en nøyaktig versjon av en registrert modell |

MCP transporterer forespørsler, skjemaer og resultater. Modellinferens, agentens
samtaletilstand og ML-beregning forblir tjenester utenfor protokollen.
Verken oppdagelse eller en verktøyannotasjon gir tillatelse til å bruke dem.

## Direkte oppsett av modell og agent

Følg [direkte generering fra leverandør](../mcp-sampling/README.md) for
det OpenAI-kompatible endepunktet, og [Foundry-integrasjonen](../mcp-foundry-agent-integration/README.md)
for prosjektendepunktet. Bruk det faktiske distribusjonsnavnet fra ressursen din,
ikke et modellnavn hentet fra en veiledning. Endepunkttyper kan ikke brukes om hverandre.

`DefaultAzureCredential` bruker den autoriserte utvikleridentiteten din eller en
administrert identitet for en distribusjon. Tildel bare rollene hver tjeneste trenger.
Tjenestens bearer-token er ikke et MCP-tilgangstoken; ikke send det
videre til en annen ressurs.

## Azure ML-konfigurasjon

ML-eksemplet godtar ikke vilkårlige abonnementer, modeller, filsystembaner
eller kjørbare jobber som verktøyargumenter. Operatøren angir:

| Variabel | Verdi |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Abonnementet som inneholder arbeidsområdet |
| `AZURE_RESOURCE_GROUP` | Ressursgruppen for arbeidsområdet |
| `AZURE_ML_WORKSPACE` | Eksisterende arbeidsområde |
| `AZURE_ML_JOB_FILE` | Absolutt bane til gjennomgått jobb/pipeline-YAML |
| `AZURE_ML_MODEL_NAME` | Eksisterende registrert modellnavn |
| `AZURE_ML_MODEL_VERSION` | Nøyaktig versjon av den registrerte modellen |

Fra `05-AdvancedTopics`, med de angitte kravene installert og en
autorisert identitet:

```powershell
python samples\ml_server.py
```

Konfigurer MCP-verten til å starte den stdio-kommandoen. `model_metadata` leser
identiteten og versjonen til den konfigurerte modellen. `submit_pipeline` kaller opp
`MLClient.jobs.create_or_update` med jobben som er lastet inn av `load_job`; verktøyet
returnerer innsendingens navn, ID og status i stedet for å hevde at den er fullført.
Den gjennomgåtte YAML-filen må vise til autorisert beregningskapasitet, miljøer og inndata.

**Innsending av en pipeline er en sideeffekt og kan medføre kostnader.** Krev godkjenning fra verten
og Azure RBAC før kjøring. De destruktive/ikke-idempotente
annotasjonene er hint, ikke en håndhevingsmekanisme. Ikke eksponer denne lokale
prosessen som en ekstern tjeneste uten autentisering, og ikke prøv automatisk på nytt etter en
usikker innsending. Distribusjon av et nytt nettbasert modelendepunkt er bevisst
en operatøroppgave, ikke en sideeffekt som skjules i modelloppdagelsen.

## Validering og øvelse

```powershell
python -m pytest tests\test_providers.py -q
```

Testene bruker gjeldende SDK-modelltyper og simuleringer av betalte/skyoperasjoner.
De tester ikke live-generering i Foundry, opprettelse av agenter, innsending til Azure ML,
modelltilgang eller distribusjon. Test dette med legitimasjon og
klargjorte ressurser; simulert atferd er ikke et bevis på faktiske tillatelser eller modellens
tilgjengelighet.

Velg én integrasjon, og tegn grensene for identitet, samtykke, datalagring og
kostnader. Test en leverandørfeil og en avvist operasjon før du kjører
den praktiske øvelsen. Ta vare på returnerte jobb-ID-er, slik at en operatør kan undersøke eller
avbryte arbeidet uten å sende det inn på nytt.

## Kontroll og oppsummering

Hvis `submit_pipeline` returnerer en jobb-ID, er treningen fullført? Nei. ID-en
bekrefter innsending, ikke fullføring; undersøk jobbstatusen separat. Verten
må godkjenne sideeffekten, og skylegitimasjon holdes atskilt fra
MCP-autorisasjon.

## Referanser

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Funksjonskall i Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Støtte for Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Hva skjer videre

**Forrige:** [Kasusstudie for modul 09](../../09-CaseStudy/README.md) ·
**Neste:** [multimodalt innhold](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->