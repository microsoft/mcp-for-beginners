# Protokollfunksjoner i en tilstandsløs MCP-applikasjon

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Alle kjørbare Python-eksempler bruker **3.13.17** og den offisielle `mcp` SDK-en
**2.3.0**. Installer [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) for
`pytest` **9.2.0** og det fastlåste avhengighetssettet.

**Trinn 5 · Avansert · Anslått tidsbruk: 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md),
og klargjør deretter [det lokale testmiljøet](../README.md#run-and-validate).
Levetid (TTL) angir hvor lenge et hurtigbufret resultat kan brukes på nytt.
JSON-RPC er meldingsformatet som brukes til forespørsler, svar og feil.
Server-sendte hendelser (SSE) formidler serverhendelser over HTTP.

## Læringsmål

- Oppdag serverfunksjoner uten en initialiseringshåndtrykk.
- Prøv verktøy, ressurser, ressursmaler og ledetekster.
- Rapporter fremdrift som er avgrenset til forespørselen, og rydd opp i avbrutt arbeid.
- Fullfør en forespørsel med flere rundreiser (MRTR).
- Skill mellom protokollfeil og feil under kjøring av verktøy.
- Bruk gjeldende hurtigbuffertips, loggregler og grenser for utvidelser.

## Kjør de faktiske eksemplene

Fra `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Serveren [tjeneren](../../../../05-AdvancedTopics/samples/advanced_server.py) og
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py) er den kjørbare kilden til denne
leksjonen. Klienten starter en ekte stdio-delprosess med `sys.executable`,
bruker `Client(..., mode="2026-07-28")`, og kaller oppdagelse, verktøyoppføring,
ressurslesing, henting av ledetekst og et verktøy som ber om tilleggsinformasjon. Den kaller ikke
`initialize()` eller annonserer Roots, Sampling eller Logging.

Klienten skriver ut `Protocol: 2026-07-28 complete`, en verktøyliste, ressursen
og resultater fra verktøyene for sammendrag og observasjon. Testkommandoen rapporterer en
bestått/mislykket-sammendrag. Hvis `mcp` importen mislykkes, aktiver miljøet fra
modulens [oppsett](../README.md#run-and-validate) og kjør kommandoene på nytt.

## Oppdagelse og metadata for forespørsler

`server/discover` annonserer støttede versjoner, funksjoner og serverens
identitet. Hver forespørsel inneholder uavhengig av dette versjonen og klientens
funksjoner i `_meta`; det anbefales å identifisere klienten. SDK-en
setter disse feltene. Oppdagelse er ikke en autentisert økt eller en tillatelse
til å utføre handlinger. Ikke stol på metadata om klientidentitet som bevis på hvem som kaller.

Klienten kaller uttrykkelig `client.session.send_discover("2026-07-28")`,
validerer det returnerte `DiscoverResult`, og tar det i bruk. I SDK 2.3.0 kan tvungen
moderne modus forhåndsutfylle en syntetisk oppdagelse; det å bare kalle
`session.discover()` etterpå beviser ikke at en spørring over ledningen fant sted.
Når det virkelige resultatet tas i bruk, oppdateres lokale metadata uten å opprette en protokolløkt.
økt.

Vellykkede vanlige resultater inneholder `resultType: "complete"`. Oppdagelse,
oppføringer, ressurslesinger og oppføringer over ressursmaler inneholder også `ttlMs`
og `cacheScope`. En TTL på null betyr at resultatet ikke kan gjenbrukes som ferskt. Private hurtigbufrede data
må fortsatt være begrenset til den som har tilgang, selv om en ressurs-URI samsvarer.
Returner en deterministisk rekkefølge på verktøyene; den trenger ikke være alfabetisk.

## MRTR

Verktøyet `prepare_brief` trenger et valg av målgruppe som ikke inneholder sensitive opplysninger:

1. Klienten kaller verktøyet med et emne.
2. Serveren kontrollerer klientens funksjon for å be om tilleggsinformasjon og returnerer et
   `InputRequiredResult` med en `elicitation/create` forespørsel og et objektskjema.
3. Klienten innhenter målgruppen og prøver det samme verktøyet på nytt med
   `inputResponses`, med en ny JSON-RPC-forespørsels-ID.
4. Serveren leser `ctx.input_responses`, validerer svaret og returnerer
   det ferdige sammendraget.

API-et på høyt nivå `Client` håndterer nye forsøk via tilbakekallingsfunksjonen. Testen
bruker også `client.session.call_tool(..., allow_input_required=True)` for å undersøke det
foreløpige resultatet og oppgi svaret eksplisitt. Den eldre
`ctx.elicit()` hjelpefunksjonen for returkanalen i SDK 2.3.0 er med vilje **ikke** brukt av den moderne
serveren. Ingen arbeid med bivirkninger utføres før svaret er validert.

En ugjennomsiktig `requestState`, hvis den finnes, må gjengis uendret. Beskytt
servertilstand som påvirker tilgang eller forretningslogikk, med integritets-, principal-,
forespørselsparameter- og utløpsbinding. Engangshandlinger krever også beskyttelse mot
gjentakelse på serversiden. Dette skrivebeskyttede målgruppeeksemplet trenger ingen videreførings-
tilstand og behandler ikke forespørsel om tilleggsinformasjon som autentisering eller godkjenning av handlinger.

## Fremdrift og avbryting

`stream_observations` behandler en avgrenset syntetisk batch. Hver fullførte
post gir `ctx.report_progress(...)`; resultatet returneres først når
batchen er fullført. En klient oppgir en tilbakekallingsfunksjon for fremdrift for å motta disse
varslingene som er avgrenset til forespørselen.

Bruk avventinger som håndterer avbryting, avgrensede batcher, tidsfrister og `finally`
opprydding. Ikke fang opp `BaseException` eller undertrykk avbryting. Avbryting av en
MCP-forespørsel ruller ikke tilbake en nedstrøms skriving. Før du prøver på nytt med en mislykket
forespørsel, bør du vurdere om applikasjonen trenger en idempotensnøkkel.

Langvarige endringsvarsler hører hjemme i `subscriptions/listen`, en strøm i POST-svaret som klienten uttrykkelig har valgt å motta,
ikke i en frittstående GET eller en SSE-kanal som gjelder for hele økten.
Fremdrift for én operasjon forblir i svarstrømmen for den operasjonen.

## Ressurser, ledetekster og feil

Serveren tilbyr `lesson://catalog`, malen
`lesson://documents/{document}`og `review_evidence`. Dokumentparameteren
er på en tillatelsesliste og tolkes ikke som en filsystembane. En ledetekst
lager forslag til modellinndata; den er ikke en kjørbar autoriseringspolicy.

| Feil | Gjeldende håndtering |
| --- | --- |
| Versjon som ikke støttes | JSON-RPC `-32022`, med støttede versjoner |
| HTTP-ruting/uoverensstemmelse i topptekst | JSON-RPC `-32020` |
| Nødvendig funksjon mangler | JSON-RPC `-32021` |
| Ressursen mangler eller parameterne er ugyldige | JSON-RPC `-32602` |
| Ukjent metode | JSON-RPC `-32601` |
| Validering av verktøy/feil hos leverandøren | Verktøyresultat med `isError: true` |

Over Streamable HTTP formidler statuskoden en del av svaret:

- En metode som ikke støttes, for eksempel den fjernede `ping`, gir HTTP `404` med
  `-32601`. Det er forskjellig fra et rent `404` fra et endepunkt som ikke snakker
  MCP i det hele tatt.
- En akseptert POST-varsling returnerer `202 Accepted` uten innhold. Kjernen fra juli
  definerer ingen klientvarsling som en HTTP-klient må sende; for å avbryte en
  HTTP-forespørsel lukker du svaret.
- Når et kall sender fremdrift før det er ferdig, fullfører serveren et
  `text/event-stream` svar. Servere BØR sende `X-Accel-Buffering: no` slik at
  proxyer ikke bufrer det, og periodiske SSE-kommentarer holder det åpent. Et kall som
  ikke sender noe, returnerer ren JSON.

`test_http_request_contract_and_boundary` og
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
i [tester/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) kontrollerer hvert tilfelle.

Hev SDK-ens `ToolError` for forventede feil ved verktøykjøring; ikke returner en
tilsynelatende vellykket streng som begynner med «Error». Ikke eksponer leverandør-
URL-er som inneholder nøkler, token eller rå unntaksdata.

## Logging og utvidelser

Skriv driftslogger til stderr for stdio, aldri stdout. Foretrekk
OpenTelemetry for telemetri i produksjon. Protokoll-Logging er foreldet; hvis du
vedlikeholder det, angi `io.modelcontextprotocol/logLevel` på **hver** forespørrende
forespørsel, og ikke send noen protokollmelding for kall som utelater det. `logging/setLevel`
og `ping` er fjernet.

Langvarige Tasks er flyttet ut av kjernen til
[Tasks-utvidelsen](https://modelcontextprotocol.io/extensions/tasks).
Avtal støtte for utvidelsen uttrykkelig. Ikke kopier tidligere eksperimentelle
`tasks/result` eller `tasks/list` eksempler inn i en aktuell implementasjon. Dette
avgrensede kjerneeksemplet annonserer ikke Tasks.

## Prøv selv

Undersøk det rå MRTR-resultatet i testen. Avslå forespørselen om tilleggsinformasjon og bekreft
at det ikke returneres noe sammendrag. Legg til en test av avbryting rundt en leverandøroperasjon
du kontrollerer, inkludert opprydding av ressursene, i stedet for å anta at avbryting
angrer en ekstern handling.

## Kontroller og oppsummer

Gir et `input_required` resultat tillatelse til en bivirkning? Nei. Det ber om
ytterligere inndata; autorisering og eventuelle nødvendige godkjenninger er separate.
Oppdagelse beskriver funksjoner, og hver gjeldende forespørsel har sine egne
metadata i stedet for å være avhengig av en protokolløkt.

## Referanser

- [Endringslogg for revisjoner](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK-kildekode for v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Hva skjer nå

**Forrige:** [tilpasset transport](../mcp-transport/README.md) ·
**Neste:** [adversarial resonnering med flere agenter](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->