# Protokolfunktioner i en tilstandsløs MCP-applikation

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Alle eksekverbare Python-eksempler bruger **3.13.17** og den officielle `mcp` SDK
**2.3.0**. Installer [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) til
`pytest` **9.2.0** og det fastlåste afhængighedssæt.

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads,
og klargøring af cloudressourcer. Gennemfør [Modul 09](../../09-CaseStudy/README.md),
og klargør derefter [det lokale testmiljø](../README.md#run-and-validate).
Levetid (TTL) angiver, hvor længe et cachelagret resultat må genbruges.
JSON-RPC er det meddelelsesformat, der bruges til anmodninger, svar og fejl.
Server-Sent Events (SSE) transporterer serverhændelser over HTTP.

## Læringsmål

- Find serverfunktioner uden et initialiseringshandshake.
- Afprøv værktøjer, ressourcer, ressourc skabeloner og prompts.
- Rapportér anmodningsafgrænset status, og ryd op i annulleret arbejde.
- Gennemfør en anmodning med flere rundrejser (MRTR).
- Skeln mellem protokolfejl og fejl under værktøjsudførelse.
- Anvend aktuelle cachehints, logningsregler og grænser for udvidelser.

## Kør de virkelige eksempler

Fra `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Serveren [server](../../../../05-AdvancedTopics/samples/advanced_server.py) og
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) er den eksekverbare kilde til denne
lektion. Klienten starter en faktisk stdio-underproces med `sys.executable`,
bruger `Client(..., mode="2026-07-28")`, og kalder funktionerne til discovery, værktøjslistevisning,
ressourcelæsning, prompt-hentning og et værktøj, der anmoder om oplysninger. Den kalder ikke
`initialize()` eller annoncerer Roots, Sampling eller Logging.

Klienten udskriver `Protocol: 2026-07-28 complete`, en værktøjsliste, ressourcen
og resultater fra værktøjerne til brief og observation. Testkommandoen viser en
bestået/mislykket-oversigt. Hvis `mcp` importen mislykkes, skal du aktivere miljøet fra
modulets [opsætning](../README.md#run-and-validate) og køre kommandoerne igen.

## Discovery og metadata for anmodninger

`server/discover` annoncerer understøttede versioner, funktioner og serverens
identitet. Hver anmodning indeholder uafhængigt sin version og klientens
funktioner i `_meta`; det anbefales at identificere klienten. SDK'et
tilføjer disse felter. Discovery er ikke en godkendt session eller en
tilladelse. Stol ikke på klientens identitetsmetadata som bevis på, hvem der kalder.

Klienten kalder eksplicit `client.session.send_discover("2026-07-28")`,
validerer det returnerede `DiscoverResult`, og anvender det. I SDK 2.3.0 kan tvungen brug af en
moderne tilstand forudfylde syntetiske discovery-oplysninger; det at kalde
`session.discover()` bagefter beviser ikke, at der blev foretaget en probe på wire-niveau.
Når det faktiske resultat anvendes, opdateres lokale metadata uden at oprette en protokol-
session.

Vellykkede almindelige resultater indeholder `resultType: "complete"`. Discovery,
lister, ressourcelæsninger og lister over ressourc skabeloner indeholder også `ttlMs`
og `cacheScope`. En TTL på nul betyder, at friskhed ikke genbruges. Private cachelagrede data
skal fortsat være afgrænset til den autoriserede bruger, selvom en ressource-URI stemmer overens.
Returnér værktøjer i en deterministisk rækkefølge; den behøver ikke være alfabetisk.

## MRTR

Værktøjet `prepare_brief` kræver et ikke-følsomt valg af målgruppe:

1. Klienten kalder værktøjet med et emne.
2. Serveren kontrollerer klientens evne til at indhente oplysninger og returnerer en
   `InputRequiredResult` med en `elicitation/create` anmodning og et objektskema.
3. Klienten indhenter målgruppen og prøver det samme værktøj igen med
   `inputResponses`, ved hjælp af et nyt JSON-RPC-anmodnings-id.
4. Serveren læser `ctx.input_responses`, validerer svaret og returnerer
   den færdige brief.

Den overordnede `Client` håndterer nye forsøg via sit callback. Testen
bruger også `client.session.call_tool(..., allow_input_required=True)` til at undersøge det
foreløbige resultat og angive svaret eksplicit. SDK 2.3.0's ældre
`ctx.elicit()` back-channel-hjælper **bruges** med vilje ikke af den moderne
server. Intet arbejde med bivirkninger udføres, før svaret er valideret.

Et uigennemsigtigt `requestState`, hvis det findes, skal gengives uændret. Beskyt
servertilstand, der påvirker adgang eller forretningslogik, med binding til integritet, identitet,
anmodningsparametre og udløbstid. Engangshandlinger kræver også beskyttelse mod
gentagelser på serversiden. Dette skrivebeskyttede målgruppeeksempel kræver ingen fortsættelses-
tilstand og behandler ikke indhentning af oplysninger som autentificering eller godkendelse af en handling.

## Status og annullering

`stream_observations` behandler en begrænset syntetisk batch. Hver fuldført
post giver `ctx.report_progress(...)`; resultatet returneres først, når
batchen er færdig. En klient angiver et status-callback for at modtage disse
anmodningsafgrænsede notifikationer.

Brug annulleringsbevidste await-kald, begrænsede batches, deadlines og `finally`
oprydning. Undlad at fange `BaseException` eller undertrykke annullering. Annullering af en
MCP-anmodning ruller ikke en efterfølgende skrivning tilbage. Før du prøver en mislykket
anmodning igen, skal du afgøre, om applikationen har brug for en idempotensnøgle.

Langvarige ændringsnotifikationer hører til `subscriptions/listen`, en tilvalgt
strøm efter POST-svaret, ikke en selvstændig GET eller en sessionsdækkende SSE-kanal.
Status for én handling forbliver på den pågældende handlings svarstrøm.

## Ressourcer, prompts og fejl

Serveren leverer `lesson://catalog`, skabelonen
`lesson://documents/{document}`og `review_evidence`. Dokumentparameteren
er på tilladelseslisten i stedet for at blive fortolket som en filsystemsti. En prompt
opretter foreslået modelinput; den er ikke en eksekverbar autorisationspolitik.

| Fejl | Aktuel håndtering |
| --- | --- |
| Ikke-understøttet version | JSON-RPC `-32022`, med understøttede versioner |
| Uoverensstemmelse i HTTP-routing/header | JSON-RPC `-32020` |
| Påkrævet funktion mangler | JSON-RPC `-32021` |
| Ressource mangler eller ugyldige parametre | JSON-RPC `-32602` |
| Ukendt metode | JSON-RPC `-32601` |
| Validering af værktøj/fejl hos udbyder | Værktøjsresultat med `isError: true` |

Over Streamable HTTP formidler statuskoden en del af svaret:

- En metode, der ikke understøttes, såsom den fjernede `ping`, returnerer HTTP `404` med
  `-32601`. Det adskiller sig fra en ren `404` fra et endepunkt, der slet ikke understøtter
  MCP.
- En accepteret POST-notifikation returnerer `202 Accepted` uden brødtekst. Core fra juli
  definerer ingen klientnotifikation, som en HTTP-klient skal sende; for at annullere en
  HTTP-anmodning skal du lukke dens svar.
- Når et kald udsender status, før det er færdigt, sender serveren et
  `text/event-stream` svar. Servere BØR sende `X-Accel-Buffering: no` så
  proxyer ikke bufferlagrer det, og periodiske SSE-kommentarer holder strømmen åben. Et kald, der
  ikke udsender noget, returnerer almindelig JSON.

`test_http_request_contract_and_boundary` og
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
i [test/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) kontrollerer hvert tilfælde.

Udløs SDK'ets `ToolError` ved forventede værktøjsfejl; returnér ikke en
tilsyneladende vellykket streng, der begynder med "Error". Eksponér ikke udbyder-
URL'er, der indeholder nøgler, tokens eller rå undtagelsesdata.

## Logning og udvidelser

Skriv driftslogfiler til stderr ved stdio, aldrig stdout. Foretræk
OpenTelemetry til telemetri i produktionsmiljøer. Protokollogning er forældet; hvis
du vedligeholder den, skal du angive `io.modelcontextprotocol/logLevel` på **hvert** anmodende
kald og undlade at sende protokolmeddelelser for kald, der ikke angiver det. `logging/setLevel`
og `ping` er fjernet.

Langvarige Tasks blev flyttet ud af core til
[Tasks-udvidelsen](https://modelcontextprotocol.io/extensions/tasks).
Forhandl eksplicit om understøttelse af udvidelser. Kopiér ikke tidligere eksperimentelle
`tasks/result` eller `tasks/list` eksempler ind i en aktuel implementering. Dette
begrænsede core-eksempel annoncerer ikke Tasks.

## Afprøv

Undersøg det rå MRTR-resultat i testen. Afvis anmodningen om oplysninger, og bekræft
at der ikke returneres nogen brief. Tilføj en annulleringstest omkring en udbyderhandling,
du selv styrer, inklusive dens oprydning af ressourcer, i stedet for at antage, at annullering
fortryder en ekstern handling.

## Kontrollér og opsummér

Giver et `input_required` resultat tilladelse til en bivirkning? Nej. Det anmoder om
yderligere input; autorisation og eventuel påkrævet godkendelse er fortsat separate.
Discovery beskriver funktioner, og hver aktuel anmodning indeholder sine egne
metadata i stedet for at være afhængig af en protokolsession.

## Referencer

- [Ændringslog for revisioner](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK-kildekode for v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Hvad er det næste

**Forrige:** [tilpasset transport](../mcp-transport/README.md) ·
**Næste:** [modstridende ræsonnement på tværs af flere agenter](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->