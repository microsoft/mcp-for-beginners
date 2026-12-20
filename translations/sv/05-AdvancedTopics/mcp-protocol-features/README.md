# Protokollfunktioner i en tillståndslös MCP-applikation

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Alla körbara Python-exempel använder **3.13.17** och den officiella `mcp` SDK:n
**2.3.0**. Installera [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) för
`pytest` **9.2.0** och den låsta uppsättningen beroenden.

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar
och molnkonfiguration. Slutför [Modul 09](../../09-CaseStudy/README.md),
och förbered sedan [den lokala testmiljön](../README.md#run-and-validate).
Time to live (TTL) anger hur länge ett cachelagrat resultat får återanvändas.
JSON-RPC är meddelandeformatet som används för begäranden, svar och fel.
Server-Sent Events (SSE) överför serverhändelser via HTTP.

## Lärandemål

- Upptäck serverfunktioner utan en initieringshandshake.
- Använd verktyg, resurser, resursmallar och prompts.
- Rapportera förloppsinformation som är begränsad till en begäran och städa upp avbrutet arbete.
- Slutför en begäran med flera tur- och returomgångar (MRTR).
- Skilj protokollfel från fel vid verktygskörning.
- Tillämpa aktuella cachetips, loggningsregler och gränser för tillägg.

## Kör de verkliga exemplen

Från `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Den [servern](../../../../05-AdvancedTopics/samples/advanced_server.py) och
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py) är den körbara källan för den här
lektionen. Klienten startar en riktig stdio-underprocess med `sys.executable`,
använder `Client(..., mode="2026-07-28")`, och anropar upptäckt, verktygslistning,
resursläsning, hämtning av prompt och ett verktyg som begär indata. Den anropar inte
`initialize()` eller annonserar Roots, Sampling eller Logging.

Klienten skriver ut `Protocol: 2026-07-28 complete`, en verktygslista, resursen
och resultat från verktygen för sammanfattning och observation. Testkommandot visar en
godkänd/underkänd-sammanfattning. Om `mcp` importen misslyckas aktiverar du miljön från
modulens [installationsanvisningar](../README.md#run-and-validate) och kör kommandona igen.

## Upptäckt och metadata för begäranden

`server/discover` annonserar vilka versioner och funktioner som stöds samt serverns
identitet. Varje begäran innehåller självständigt sin version och klientens
funktioner i `_meta`; det rekommenderas att identifiera klienten. SDK:n
stämplar in dessa fält. Upptäckt är inte en autentiserad session eller ett
behörighetsbeviljande. Lita inte på klientens identitetsmetadata som bevis på vem anroparen är.

Klienten anropar uttryckligen `client.session.send_discover("2026-07-28")`,
validerar det returnerade `DiscoverResult`, och tillämpar det. I SDK 2.3.0 kan ett tvingat
modernt läge förifylla syntetisk upptäcktsinformation; att bara anropa
`session.discover()` därefter bevisar inte att en avfrågning över nätet gjordes.
När det verkliga resultatet tillämpas uppdateras lokal metadata utan att en protokollsession
skapas.

Vanliga lyckade resultat innehåller `resultType: "complete"`. Upptäcktsresultat,
listor, resursläsningar och resursmallistor innehåller också `ttlMs`
och `cacheScope`. TTL noll innebär att aktualiteten inte återanvänds. Privata cachelagrade data
måste fortsatt vara begränsade till den behöriga anroparen, även om en resurs-URI matchar.
Returnera en deterministisk ordning på verktygen; den behöver inte vara alfabetisk.

## MRTR

Verktyget `prepare_brief` behöver ett val av målgrupp som inte är känsligt:

1. Klienten anropar verktyget med ett ämne.
2. Servern kontrollerar klientens förmåga till elicitering och returnerar en
   `InputRequiredResult` med en `elicitation/create` begäran och ett objektschema.
3. Klienten samlar in målgruppen och försöker igen med samma verktyg med
   `inputResponses`, med ett nytt JSON-RPC-begärande-ID.
4. Servern läser `ctx.input_responses`, validerar svaret och returnerar
   den färdiga sammanfattningen.

Det högnivåbaserade `Client` hanterar nya försök via återanropsfunktionen. Testet
använder också `client.session.call_tool(..., allow_input_required=True)` för att granska det
mellanliggande resultatet och uttryckligen ange svaret. SDK 2.3.0:s äldre
`ctx.elicit()` hjälpfunktion för motkanalen **används** inte av den moderna
servern. Inget arbete med bieffekter utförs innan svaret har validerats.

En ogenomskinlig `requestState`, om den finns, måste återges oförändrad. Skydda
servertillstånd som påverkar åtkomst eller affärslogik med integritetskontroller och bindning till huvudidentitet,
begärandeparametrar och förfallotid. Engångsåtgärder behöver också skydd mot
återuppspelning på serversidan. Det här skrivskyddade målgruppsexemplet behöver inget tillstånd för fortsättning
och betraktar inte elicitering som autentisering eller godkännande av en åtgärd.

## Förlopp och avbrytande

`stream_observations` bearbetar en begränsad syntetisk batch. Varje färdig
post ger upphov till `ctx.report_progress(...)`; resultatet returneras först när
batchen är klar. En klient anger en återanropsfunktion för förloppet för att ta emot dessa
aviseringar som är begränsade till begäran.

Använd avbrytningsmedvetna await-anrop, begränsade batchar, tidsgränser och `finally`
rensning. Fånga inte upp `BaseException` eller undertryck avbrytande. Att avbryta en
MCP-begäran återställer inte en nedströms skrivning. Innan du försöker igen med en trasig
begäran bör du avgöra om applikationen behöver en idempotensnyckel.

Långlivade ändringsaviseringar hör hemma i `subscriptions/listen`, en ström efter POST-svaret som klienten valt att använda,
inte i en fristående GET-begäran eller en SSE-kanal för hela sessionen.
Förloppsinformation för en åtgärd stannar i åtgärdens svarström.

## Resurser, prompts och fel

Servern tillhandahåller `lesson://catalog`, mallen
`lesson://documents/{document}`och `review_evidence`. Dokumentparametern
är tillåten enligt en lista i stället för att tolkas som en filsökväg. En prompt
skapar föreslagna modellindata; den är inte en körbar behörighetspolicy.

| Fel | Aktuell hantering |
| --- | --- |
| Version som inte stöds | JSON-RPC-fel `-32022`, med versioner som stöds |
| HTTP-routning/avvikande header | JSON-RPC-fel `-32020` |
| Nödvändig funktion saknas | JSON-RPC-fel `-32021` |
| Resurs saknas eller parametrarna är ogiltiga | JSON-RPC-fel `-32602` |
| Okänd metod | JSON-RPC-fel `-32601` |
| Validering av verktyg/fel hos leverantören | Verktygsresultat med `isError: true` |

Med Streamable HTTP förmedlar statuskoden en del av svaret:

- En metod som inte stöds, till exempel den borttagna `ping`, returnerar HTTP `404` med
  `-32601`. Det skiljer sig från ett obearbetat `404` från en slutpunkt som inte alls stöder
  MCP.
- En accepterad POST-begäran med en avisering returnerar `202 Accepted` utan innehåll. Kärnspecifikationen från juli
  definierar ingen klientavisering som en HTTP-klient behöver skicka; för att avbryta en
  HTTP-begäran stänger du dess svar.
- När ett anrop skickar förloppsinformation innan det är klart skickar servern ett
  `text/event-stream` svar. Servrar BÖR skicka `X-Accel-Buffering: no` så att
  proxyservrar inte buffrar det, och periodiska SSE-kommentarer håller det vid liv. Ett anrop som
  inte skickar något returnerar vanlig JSON.

`test_http_request_contract_and_boundary` och
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
i [tester/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) kontrollerar varje fall.

Kasta SDK:ns `ToolError` för förväntade verktygsfel; returnera inte en
till synes lyckad sträng som börjar med "Error". Exponera inte leverantörs-
URL:er som innehåller nycklar, token eller råa undantagsdata.

## Loggning och tillägg

Skriv driftloggar till stderr för stdio, aldrig stdout. Föredra
OpenTelemetry för telemetri i driftsatta system. Protokollloggning är inaktuell; om du
fortfarande underhåller den, ange `io.modelcontextprotocol/logLevel` för **varje** begärande
anrop och skicka inget protokollmeddelande för anrop där det saknas. `logging/setLevel`
och `ping` har tagits bort.

Långvariga Tasks har flyttats ut ur kärnan till
[Tasks-tillägget](https://modelcontextprotocol.io/extensions/tasks).
Förhandla uttryckligen om stöd för tillägg. Kopiera inte tidigare experimentella
`tasks/result` eller `tasks/list` exempel till en aktuell implementation. Det här
begränsade kärnexemplet annonserar inte Tasks.

## Öva

Granska det råa MRTR-resultatet i testet. Avböj eliciteringen och bekräfta
att ingen sammanfattning returneras. Lägg till ett avbrytningstest runt en leverantörsåtgärd
som du kontrollerar, inklusive dess resursrensning, i stället för att anta att avbrytande
återställer en extern åtgärd.

## Kontrollera och sammanfatta

Auktoriserar ett `input_required` resultat en bieffekt? Nej. Det begär
ytterligare indata; behörighet och eventuellt nödvändigt godkännande är separata saker.
Upptäckt beskriver funktioner, och varje aktuell begäran innehåller sin egen
metadata i stället för att förlita sig på en protokollsession.

## Referenser

- [Ändringslogg för revisioner](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK-källkod för v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Nästa steg

**Föregående:** [anpassad transport](../mcp-transport/README.md) ·
**Nästa:** [adversariellt resonemang med flera agenter](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->