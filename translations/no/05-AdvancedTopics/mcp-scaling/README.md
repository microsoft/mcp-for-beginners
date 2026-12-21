# Skaler en tilstandsløs MCP-applikasjon

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kjørbare eksempler bruker Python **3.13.17**, `mcp` **2.3.0**, og modulens
[låste avhengigheter](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Beregnet tid: 60–120 minutter**, utenom oppsett, nedlastinger,
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
Skalering øker kapasiteten ved å legge til ressurser eller kopier av tjenesten (replikaer).
For eksempel er p95-latens svartiden som 95 % av de
målte forespørslene ble fullført innenfor.
Levetid (TTL) er tidsintervallet et mellomlagret resultat kan brukes på nytt.
En idempotent operasjon kan gjentas uten å føre til en ekstra effekt.
Serverutsendte hendelser (SSE) formidler serverhendelser over HTTP. JSON-RPC er
meldingsformatet som brukes for forespørsler og svar.

## Læringsmål

- Skaler replikaer uten å være avhengig av MCP-tilstand for tilkoblinger.
- Begrens CPU, I/O, samtidighet og leverandørkostnader.
- Bruk hurtigbufringshint uten å krysse autorisasjonsgrenser.
- Utform feilhåndtering, og mål gjennomstrømning og halelatens.

## Ta utgangspunkt i den faktiske protokollen

Bruk [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Den tilbyr et aritmetisk
verktøy, bruker Streamable HTTP og
binder bare til loopback med Host- og Origin-kontroller.

Fra `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Serveren lytter på `http://127.0.0.1:8000` og fortsetter å kjøre til du
trykker Ctrl+C. En prosess som kjører, viser ikke i seg selv at løsningen kan skaleres. Hvis
porten allerede er i bruk, må du stoppe den andre lokale tjenesten eller velge en ledig port i
en kopi av eksemplet før du prøver på nytt.

Dette er en lokal fixture **med offentlige data,**, ikke en autentisert utrulling.
For beskyttede arbeidsbelastninger kan du ta utgangspunkt i
[OAuth-eksemplet](../mcp-oauth2-demo/README.md) og
[sikkerhetskravene](../mcp-security/README.md) før du eksponerer en tjeneste.

## Horisontal og vertikal skalering

Hver gjeldende forespørsel inneholder protokollversjon og klientfunksjoner;
det finnes ingen initialiseringshåndtrykk eller `Mcp-Session-Id`. Tilstandsløse
replikaer kan håndtere uavhengige forespørsler. Oppdagelse oppretter ikke klebrige økter,
og kataloglister varierer ikke fra tilkobling til tilkobling.

Oppbevar applikasjonstilstand i en autorisert deltjeneste, med referanser via
håndtak som serveren har opprettet eksplisitt.
[Context-fixturen](../../../../05-AdvancedTopics/samples/advanced_server.py) lagrer med hensikt de
kortlivede håndtakene i én prosess: Den viser eierskap og utløp,
**ikke** et distribuert lager. Hvis du flytter den bak en lastbalanserer uten å
erstatte lagringen, blir håndtakene utilgjengelige på andre replikaer.

For vertikal skalering bør du gjenbruke leverandørtilkoblinger, gjøre I/O-avbruddsbevisst,
unngå å blokkere hendelsesløkken og begrense arbeid per kall. Søkeserveren
gjenbruker én HTTP-klient; `stream_observations` godtar bare 1–10 poster.
Bruk et avgrenset arbeiderutvalg for CPU-krevende arbeid i stedet for å opprette et ubegrenset antall
oppgaver.

## Hurtigbufring

Oppdagelse, lister og ressurslesinger inkluderer `ttlMs` og `cacheScope`.
Respekter en TTL på null og skillet mellom offentlige og private hurtigbufferdata.
Hurtigbuffernøkler for beskyttet innhold må inneholde autorisasjonskonteksten og
relevante parametere; en delt URI alene er ikke nok.

Returner verktøy i en stabil rekkefølge, og ugyldiggjør hurtigbufrede data med hensikt.
Ikke hurtigbufre et tidsavbrudd hos en oppstrømsleverandør eller en autorisasjonsfeil som et tomt,
vellykket resultat. Følg leverandørens regler for aktualitet og lisensiering.

## Pålitelighet og observerbarhet

Sett tidsfrister fra ende til ende og tidsavbrudd per leverandør. Begrens antall nye forsøk, legg til tilfeldig forsinkelse
der det passer, og krev idempotens i applikasjonen for gjentatte bivirkninger.
At en tilkobling brytes, beviser ikke at en operasjon ikke ble utført.
SSE-hendelses-ID-er og `Last-Event-ID` videresending hører ikke til den gjeldende
transporten; send en passende forespørsel på nytt med en ny JSON-RPC-ID.

Mål forespørselsrate, feilrate, kødybde, ressursbruk og p50/p95/p99
latens. Ikke ta med tokener eller private verktøydata i telemetrien. Skill mellom
avviste forespørsler, feil hos leverandører og protokollfeil.

## Praktiske øvelser og dokumentasjon

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Dette er funksjonelle kontroller, ikke en kapasitetsreferanse. Utform en belastningstest
med en fast arbeidsbelastning, en grense for samtidighet, en mållatens og et feilbudsjett.
Kjør den mot to beskyttede replikaer og et delt kontekstlager. De lokale
kontrollene fastslår ikke distribuert belastning, automatisk skalering eller skysvikt; dette
krever en klargjort utrulling og målinger.

## Kontroll og oppsummering

Kan to replikaer trygt dele konteksthåndtakene i denne fixturen slik den er skrevet? Nei.
Håndtakene ligger i én prosess. En utrulling med flere replikaer krever et
autorisert delt lager, kontroller ved hver bruk og målt kapasitet, i stedet for
å anta at funksjonelle tester fastslår et mål for gjennomstrømning.

## Hva nå

**Forrige:** [kall en modell direkte](../mcp-sampling/README.md) ·
**Neste:** [sikkerhet](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->