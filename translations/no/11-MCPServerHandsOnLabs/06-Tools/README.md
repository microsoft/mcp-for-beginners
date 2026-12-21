# Verktøyutvikling

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Alle verktøyene ligger i [den kanoniske serveren](../../../../11-MCPServerHandsOnLabs/solution/server.py); ikke sett sammen
en ny applikasjon av delvise kodeutdrag.
Beregn 45–90 minutter, utenom oppsettet. Fullfør
[serverimplementasjonen](../05-MCP-Server/README.md) og installer
[testkravene](../solution/README.md#run-without-external-services).

## Læringsmål

- Utform verktøy med validerte parametere.
- Implementer databaseaksess som motstår SQL-injeksjon.
- Eksponer nyttig introspeksjon av skjemaet.
- Bygg tilpasset salgsanalyse.
- Gjør feil eksplisitte, og håndter manglende data uten å dikte opp data.
- Avgrens verktøyarbeidet og mål ytelsen.

## Velg en smal kontrakt

| Verktøy | Påkrevde forretningsargumenter | Resultat |
| --- | --- | --- |
| `health` | `store_id` | Databasens tilgjengelighet |
| `schema` | `store_id` | Synlig detaljhandelstabell/kolonnemetadata |
| `sales_summary` | `start`, `end`; `store_id` levert eller valgt gjennom MRTR | Omsetningsaggregater for de 50 mestselgende produktene |
| `search_products` | `store_id`, `query`; valgfritt, avgrenset `limit`, `mode` | Semantiske eller hybride produkttreff |
| `recommend_products` | `store_id`, positive `product_id`; valgfritt, avgrenset `limit` | Lignende autoriserte produkter, seed-produktet utelatt |

Datoene angir et halvåpent intervall `[start, end)` på høyst 366 dager. Søketeksten
er på 1–1000 tegn; resultatgrensene er 1–50. Butikkidentifikatorer har et
avgrenset format, men **principalens tillatelsesliste,**, ikke formatet, gir tilgang.

Skrivebeskyttede verktøyannotasjoner hjelper verter med å ta beslutninger. De håndhever ikke
tillatelser. Autorisasjon, skrivebeskyttede transaksjoner, SELECT-only-rettigheter, RLS,
og parameterisering gjør det.

## Erstatt vilkårlig SQL med navngitte spørringer

Appen støtter skjemafinning og inntektsanalyse gjennom eksplisitte
operasjoner. Modellen kan ikke sende inn SQL, velge en tilkoblings-
rolle, angi RLS-kontekst direkte eller oppgi vilkårlige identifikatorer.

Se gjennom `SALES_SQL` og `SEARCH_SQL` i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Butikk-ID-er, datoer, vektorer, tekst og grenser sendes som bundne verdier. En nøkkelordblokkering
eller en strengkontroll for «bare SELECT» er ikke en SQL-parser eller en sikkerhetsgrense.

Hvis du vil legge til en ny rapport, angir du forretningsparametrene, skriver en fast spørring,
avgrenser tenant-koblingene og tester autorisasjon og SQL-binding før du registrerer
verktøyet. Hvis identifikatorer må variere, knytter du et lite, eksplisitt enum til faste SQL-
fragmenter; plassholdere binder verdier, ikke SQL-syntaks.

## Følg MRTR-flyten

Kall `sales_summary` med datoer, men uten en butikk:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Dette er et parameterobjekt for et verktøykall, ikke en fullstendig rå JSON-RPC-konvolutt.
SDK-en legger til gjeldende forespørselsmetadata.

Serveren returnerer `input_required` med en `inputRequests.store` oppføring der
metoden er `elicitation/create` og hvis `params.requestedSchema` er et objekt
skjema. En kompatibel klient innhenter valget og prøver deretter det samme verktøyet
og argumentene med `inputResponses`. Gjengi ugjennomsiktige `requestState` uendret hvis
SDK-en returnerte en.

Behandleren bruker `ctx.input_responses` og `types.ElicitResult` i Python,
ikke gjetninger om attributter med camelCase-stil fra wire-formatet. Den kontrollerer om handlingen er å godta/avslå/eller avbryte, validerer den valgte verdien og autoriserer på nytt før spørringen. Ingen database
arbeid
utføres i spørsmålsrunden eller ved avbrytelse.

Den gjeldende flyten trenger ikke noe fortsettelseshåndtak for applikasjonen: datoene forblir
eksplisitte, og butikksvaret er ikke en tilgangsbillett. Ikke stol på gjenspillede eller
uoppfordrede inndataresponser som autorisasjon. Hvis en senere øvelse legger til
arbeid som krever godkjenning, knytt godkjennings-/tilstanden til den autentiserte innringeren og
den nøyaktige handlingen; dette eksempelet med butikkvalg er ikke godkjenning av bivirkninger.

## Returner fakta og nyttige feilmeldinger

Rapporten bruker en `CallToolResult` med menneskelesbart innhold og
`structured_content`. Andre verktøy returnerer ordbøker som SDK-en pakker inn i
gjeldende resultater. En nektet butikk, et ugyldig intervall, en manglende embedding eller en avhengighets-
feil er en feil, aldri en vellykket tom reserveverdi.

Søk går ikke stille over til nøkkelordresultater hvis embedding-tjenesten feiler.
Gjør feilen synlig slik at verten kan forklare den, prøve på nytt under en eksplisitt,
avgrenset policy eller velge et annet verktøy. Ikke lekk leverandørsvar eller
databaseforbindelsesdetaljer til modellen.

## Øvelse

Fra `solution`kjører du MRTR- og valideringstestene:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Sammenlign kall med manglende butikk, avbrutt butikkvalg og uautorisert butikk i
[testkilden](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Bekreft
at et valg av Redmond under en Seattle-only-prinsipal ikke berører verken
repositoriet eller leverandøren.

Utform en avgrenset lagerrapport ved hjelp av den eksisterende lagerkolonnen for produkter.
Angi autorisasjons- og utdataavtalen før du legger den til. Mål
spørringen på reelle data i stedet for å behandle små tider fra frakoblede tester som belastnings-
testresultater.

Kontroller forståelsen: En forespørsel om butikk gjennom MRTR gir inndata,
ikke tillatelse. Serveren må autorisere den valgte butikken før tilgang til
repositoriet eller leverandøren.

## Dette har du lært

Gode verktøy eksponerer forretningsoperasjoner, ikke rå myndighet.
[Forrige: serverimplementering](../05-MCP-Server/README.md) |
[Neste: semantisk søk](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->