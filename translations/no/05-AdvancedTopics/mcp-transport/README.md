# Tilpass en transport uten å endre MCP

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17** og den offisielle `mcp` SDK-en **2.3.0**, låst til versjonen i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Beregnet 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
En transport frakter MCP-meldinger mellom en klient og en server.
En giftmelding mislykkes gjentatte ganger under behandling og krever en bevisst
håndteringspolicy i stedet for en endeløs løkke med nye forsøk.
En idempotent operasjon kan gjentas uten å føre til en ekstra virkning.
Server-sendte hendelser (SSE) er en måte for en server å sende hendelser over HTTP på.
JSON-RPC er meldingsformatet som brukes for forespørsler og svar.
En forespørsel med flere rundreiser (MRTR) lar en server be om inndata før klienten
prøver operasjonen på nytt med et svar.

## Læringsmål

- Skill JSON-RPC/fra MCP-semantikk og transportens leveringsmekanisme.
- Implementer begrensede køer, korrelasjon av svar og opprydding etter kansellering.
- Bevar metadata per forespørsel og gjeldende oppdagelsesatferd.
- Evaluer Event Grid-/og Event Hubs-utforminger uten å finne på SDK-grensesnitt.
- Foretrekk standardtransporter når en klient må kunne koble seg til på en interoperabel måte.

## Kjør eksemplet

Den [køtransporten](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrerer
adaptergrensen. Den bruker offentlige lavnivå- `Server` tilbakekall,
offisielle SDK-minnestrømmer og `ClientSession`.

Fra `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Køeksemplet viser et `echo` verktøy og skriver ut `Bounded queue transport`.
Testene viser et sammendrag av beståtte/og mislykkede tester. Hvis `mcp` ikke kan importeres, aktiverer du
miljøet fra [moduloppsettet](../README.md#run-and-validate).

To begrensede køer med én melding hver frakter `SessionMessage` objekter mellom
klienten og serveren. SDK-en håndterer forespørsels-ID-er, oppdagelse, versjonsmetadata,
skjemaer og svarinnhyllinger. Adapteren starter serveren i en oppgavegruppe
og kansellerer og/venter på at den avsluttes når tilkoblingen lukkes. Validering av nyttelasten
begrenser ekkoinndataene til 1 000 tegn.

Dette er en **undervisningstransport i én prosess**, ikke et meglertrådformat,
en varig kø eller en distribuert autoriseringsmekanisme. Den hevder ikke å støtte
tilkobling til Event Grid, Event Hubs, Kafka eller Pulsar. En ekte nettverksadapter
må serialisere og validere rammer og autentisere motpartene sine uavhengig.

## Bevar gjeldende kontrakt

Hver forespørsel er selvstendig; oppdagelse oppretter ikke en økt.
Bruk `server/discover`, versjon og klientfunksjoner per forespørsel, og
`resultType` for resultater. Stabil listevisning inkluderer gjeldende hurtigbuffertips. Hold
transportens meldingsidentitet atskilt fra JSON-RPC-forespørsels-ID-en.

Lever framdrifts- og diagnosedvarsler som er avgrenset til forespørselen, sammen med
den opprinnelige operasjonen. Returner MRTR- `input_required` resultater og behandle
klientens nye forsøk i stedet for å sende uoppfordrede omvendte RPC-kall. Valider all
videreføringstilstand, og ikke utled autorisering fra en køpartisjon.

Minst én gang-levering fra en varig megler gjør ikke et verktøy med bivirkninger
nøyaktig én gang. Definer idempotens i applikasjonen, undertrykking av duplikater, begrenset
oppbevaringstid, frister, kansellering og håndtering av giftmeldinger. Gjenlevering
etter et usikkert utfall må ikke føre til at en betalingsoperasjon utføres to ganger i stillhet.

## Standardalternativ med HTTP

HTTP- [eksemplet](../../../../05-AdvancedTopics/samples/http_server.py) bruker den offisielle Streamable HTTP-
transporten og kontrollerer Host og/Origin på loopback-adressen. Kjør det fra modulens katalog:

```powershell
python samples\http_server.py
```

Gjeldende POST-forespørsler inneholder `Mcp-Method` og `Mcp-Name` der det kreves.
`MCP-Protocol-Version` og metadata i brødteksten må stemme overens. GET-strømmer, SSE-hendelses-
ID-er, `Last-Event-ID` gjenlevering og protokollens øktoverskrifter er ikke en del av
den gjeldende transporten. Langvarige endringsvarsler bruker en strøm av
`subscriptions/listen` POST-forespørsler som er aktivert ved behov.

Den lokale aritmetikkserveren er med vilje uten autentisering og inneholder ingen
beskyttede data. Bruk [OAuth-eksemplet](../mcp-oauth2-demo/README.md) før du
utformer en beskyttet ekstern utrulling.

## Utformingsøvelse for Event Grid og Event Hubs

Behold et standard MCP-endepunkt ved kanten, og bruk megleren bak et verktøy
med mindre både klienten og serveren bevisst implementerer den samme egendefinerte
transporten. Dette bevarer klientinteroperabiliteten og skiller meglerens
leveringssemantikk fra protokollatferden.

For Event Grid må du avgjøre hvordan en webhook bekrefter mottak separat fra
fullføring av verktøyet, hvordan duplikathendelser oppdages, og hvor et svar kan
hentes. For Event Hubs må du definere partisjonsnøkler, kontrollpunkter for konsumenter,
rekkefølge og oppbevaringstid. I begge utformingene må du bruke administrerte legitimasjonsopplysninger, minste
privilegium, kryptering, sikker telemetri og autorisering per operasjon.

Test levering utenfor rekkefølge, duplikatlevering, for store meldinger,
kansellering, utløpte forespørsler og tapte svar. Mål ventetid og kødybde
under en begrenset arbeidsbelastning. Testene i køeksemplet dokumenterer ikke faktisk
levering fra Azure-meglere, utrulling eller ytelse; dette krever klargjorte
ressurser og egne tester.

## Kontroll og oppsummering

Gir eksemplet med kø i én prosess varig levering? Nei. De begrensede
køene demonstrerer meldingsutveksling og opprydding i én prosess. En distribuert
adapter trenger autentisering, levering og avspillingsatferd som er verifisert uavhengig,
samtidig som MCP-kontrakten for forespørsler og svar bevares.

## Referanser

- [Transportkrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Hva skjer videre

**Forrige:** [kontekstarbeid](../mcp-contextengineering/README.md) ·
**Neste:** [protokollfunksjoner](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->