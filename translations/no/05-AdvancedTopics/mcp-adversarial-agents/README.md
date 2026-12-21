# Adversarial resonnering med flere agenter med MCP

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17**, `mcp` **2.3.0**, og `openai` **3.44.0**, låst til versjonene i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Beregnet tid: 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
Her betyr adversarial at agentene bevisst vurderer motstridende argumenter;
det gir dem ikke tillatelse til å omgå verktøysikkerhetstiltak.
En grunnlinje er en sammenligningstilnærming, for eksempel å besvare de samme spørsmålene
med én agent, som du evaluerer debatten opp mot.

## Læringsmål

- Gi uavhengige agenter motstridende resonneringsroller basert på felles MCP-belegg.
- Bevar proveniens, samtidig som samtalen til hver agent holdes separat.
- Legg til et avgrenset dommertrinn som rapporterer usikkerhet.
- Skill mellom enighet i debatten og korrekthet, og håndhev verktøyreglene sentralt.

## Utforsk eksemplet

Funksjonen [debate](../../../../05-AdvancedTopics/samples/debate.py) bruker den gjeldende SDK-en for leverandøren og en
offisiell MCP `Client`. Den henter det samme skrivebeskyttede belegget via
`route_query`, og sender det deretter til to uavhengige Responses-kall:

| Rolle | Instruksjon |
| --- | --- |
| For | Argumenter for påstanden, og vis til kilden og usikkerheten |
| Mot | Argumenter mot påstanden med det samme belegget |
| Dommer | Sammenlign begge argumentene med belegget; enighet er ikke bevis |

`asyncio.TaskGroup` avgrenser de to parallelle argumentoppgavene og avbryter
søskenoppgaven hvis én feiler. Et tredje, separat kall til leverandøren vurderer resultatene.
Hvert argument har en utdataøvre grense på 400 token; dommeren har en grense på 500 token.
Det finnes ingen rekursiv oppretting av agenter eller ubegrenset debattsløyfe.

Belegget kommer fra den eksplisitte syntetiske testfixturen i
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Det presenteres ikke som
værdata i sanntid eller som en erstatning ved feil hos leverandøren. For en praktisk øvelse i
sanntidsundersøkelser kan du med hensikt erstatte den med den
[testede søkeserveren](../web-search-mcp/README.md), og beholde URL-er og datoer.

## Kjør og test

Fra `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Testen kaller `debate` med en faktisk, moderne MCP-klient og en simulert
leverandør. Den kontrollerer det delte belegget, de motstridende rollene, de separate kallene,
inndataene til dommeren, utdataøvre grensene og feilhåndteringen. Broen til
[Foundry](../mcp-foundry-agent-integration/README.md) gir mønsteret for
distribusjon og legitimasjon for et vertsprogram i sanntid.

For å starte en debatt fra verten må du oppgi den konfigurerte klienten for leverandøren,
`Client(..., mode="2026-07-28")`, distribusjonsnavnet og en avgrenset påstand.
Hold legitimasjonen for leverandøren utenfor ledetekster og verktøyargumenter.
De lokale testene undersøker ikke debatter med aktive modeller eller fastslår kvalitetsforbedringer
eller hvordan fakturering for skytjenester fungerer. Evaluering av dette krever legitimasjon
og et evalueringsdatasett.

## Begrensninger og sikkerhet

To agenter kan dele samme falske premiss. En dommer kan foretrekke velformulert tekst
framfor belegg. Evaluer mønsteret mot en grunnlinje med én agent ved hjelp av
spørsmål med kjente svar, kontroller av kildehenvisninger og menneskelig gjennomgang. Mål også
ekstra forsinkelse og kostnader, i tillegg til feilraten.

Tilgang til verktøy er fortsatt en beslutning om vertens/serverpolicy. Motstridende roller gir ikke
tillatelse til å kjøre kode, bla gjennom private ressurser eller omgå godkjenninger.
Dette eksemplet tilbyr bevisst ikke noe vilkårlig verktøy for kodekjøring.
Hentet tekst forblir data som ikke er til å stole på, selv når begge agentene siterer den.

MCP har ingen protokolløkt som implisitt deler agenthistorikk. Denne
funksjonen sender en eksplisitt pakke med belegg til separate kall til leverandøren.
Hvis du lagrer debattartefakter, må du knytte referanser til den autentiserte brukeren,
begrense lagringstiden og kreve ny autorisering ved lesing.

## Øvelse

Lag et lite evalueringssett med tvetydige og falske påstander. Sammenlign resultatene for
én agent, debatt og menneskelig gjennomgang. Legg til et tilfelle der leverandøren feiler,
og bekreft at programmet rapporterer feilen i stedet for å finne på et
argument eller erklære enighet.

## Kontroller og oppsummer

Hvis begge agentene er enige, er påstanden bevist? Nei. De kan dele et falskt premiss
eller villedende belegg. Kontroller kildene uavhengig og sammenlign debatten
med en grunnlinje; verten håndhever fortsatt de samme verktøytillatelsene.

## Hva er det neste?

**Forrige:** [protokollfunksjoner](../mcp-protocol-features/README.md) ·
**Neste:** gå tilbake til [indeksen over avanserte emner](../README.md) for å velge et annet emne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->