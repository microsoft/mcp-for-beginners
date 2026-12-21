# Implementering av MCP-server

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Den [delte kildekoden](../../../../11-MCPServerHandsOnLabs/solution/server.py) bruker den offisielle SDK-ens
høynivå- `MCPServer` klasse.
Sett av 45–90 minutter, eksklusive oppsett. Fullfør [lab 04](../04-Database/README.md)
og konfigurer den begrensede databaseinnloggingen for å kjøre den faktiske klienten. De
frakoblede protokolltestene trenger bare det [lokale oppsettet](../solution/README.md#run-without-external-services).

## Læringsmål

- Bygg en oversiktlig MCP-server med den gjeldende offisielle SDK-en.
- Integrer tilkoblingspooling og eksplisitt feilhåndtering.
- Opprett verktøy for skjemainspeksjon og spørringskjøring.
- Begrens RLS-konteksten til én enkelt operasjon.
- Legg til helsesjekker og observerbarhet.
- Test lokalt og koble til en kompatibel VS Code-vert.

## Les komposisjonsrøttene

Serverfabrikken [serverfabrikken](../../../../11-MCPServerHandsOnLabs/solution/server.py) godtar en `Repository`, en
`Embedder`og en betrodd `Principal`. Den registrerer fem verktøy i en fast rekkefølge.
Produksjonsoppsettet `main` oppretter disse avhengighetene innenfor SDK-ens levetid;
testene injiserer eksterne grenser, men bruker fortsatt den faktiske SDK-ruteren.

De to sentrale importene, kopiert fra den testede kildekoden, er:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` er begrenset til én forespørsel. Den gir gjeldende protokollmetadata og MRTR-
inndataresponser. Den er ikke et sted å beholde en brukers/valg av butikk for senere
kall, og hjelpefunksjonene for protokollens loggvarsler er foreldet i
2026-07-28; logg i stedet til stderr med Pythons `logging` modul.

`dependencies` i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) åpner og lukker asyncpg-
poolen, Entra-legitimasjonen og HTTP-klienten. Oppstart avviser superbruker- og
`BYPASSRLS` kjøreroller. Følg [lab 04](../04-Database/README.md) for å sikre at
rollen også ikke er eier, og bare har de tiltenkte rettighetene.

## Oppdag før du kaller verktøy

Kjør [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), ikke en eldre initialiseringssekvens.
Den bruker `Client(..., mode="2026-07-28")` og sender eksplisitt
`client.session.send_discover("2026-07-28")` før `client.call_tool`.
Den validerer svaret med `types.DiscoverResult.model_validate`, tar i bruk
dette resultatet og kontrollerer at `client.session.protocol_version` er `2026-07-28`.
I SDK 2.3.0 forhåndslaster fast modus syntetisk oppdagelsesinformasjon: å kalle
`client.session.discover()` alene kan returnere denne hurtigbufferen uten å kontakte
serveren. Å sende forespørselen eksplisitt bekrefter faktisk støtte fra serveren.

SDK-en oppretter reservert metadata per forespørsel og serialiserer Python-
snake_case felt til protokollnavn. Vellykkede svar på ledningen inneholder
`resultType: "complete"`; MRTR-svar inneholder `resultType: "input_required"`.
Versjoner som ikke støttes, gir `-32022`, slik trådtesten viser.

Ikke legg til alternativer for initialisering av tilkoblings-/økten. Argumenter for butikk og dato hører til hver enkelt forespørsel. Appen bruker med vilje stdio i en lokal øvelse;
fjerntilgang via Streamable HTTP krever en separat
grense for
[autorisasjon](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Kjør applikasjonen

Fullfør [oppsettet](../solution/README.md) og klargjør en database først.
Fra `solution`, med betrodde miljøverdier angitt:

```powershell
.\.venv\Scripts\python.exe client.py
```

Dette starter serveren som en underprosess, oppdager den og ber om
Seattle-rapporten for `[2026-01-01, 2027-01-01)`. Med syntetiske seed-data
inneholder rapporten Rain jacket, to enheter og inntekter på `"160.00"`. Feil fører til at
klienten feiler, i stedet for å skrive ut et tomt «vellykket» resultat.

Hvis en annen vert skal starte prosessen, konfigurer den til å kjøre `server.py`
med det samme virtuelle miljøet. Ikke skriv ut bannere eller diagnostikk
manuelt til stdout; stdio-transporten eier stdout. Logging bruker stderr.

## Undersøk helse og feil

`health(store_id)` autoriserer butikken og kontrollerer databasen ved hjelp av den samme
transaksjonsavgrensede banen som dataverktøyene. Dette er ikke et offentlig, uautentisert
administrasjonsendepunkt. `schema(store_id)` returnerer tabell-/kolonnemetadata
som er synlige for den begrensede rollen, ikke innholdet i kundeposter.

Kjør de frakoblede protokolltestene før du kobler til eksterne tjenester:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testene kjører hvert verktøy gjennom offisiell SDK-ruting og kontrollerer den rå
stdio-protokollen uavhengig. De bekrefter ikke at en aktiv database er klar.

## Øv

Spor `sales_summary` dekoratøren, skjemaet, argumentvalideringen, principal-
kontrollen, repository-kallet og det serialiserte resultatet. Kjør `solution`den
eksisterende testen for ugyldige forespørsler:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Undersøk tilfellet med datointervall, og bekreft at testen forventer at ingen avhengigheter kalles.
Sammenlign en verktøyfeil med en protokollfeil for en revisjon som ikke støttes.

Sjekk forståelsen din: Et ugyldig datointervall er en verktøyfeil; en protokollversjon som ikke støttes, avvises ved
protokollgrensen med `-32022`.

## Dette har du lært

SDK-en sørger for protokollmekanikken; applikasjonskoden sørger for avgrensede
operasjoner og autorisasjon. [Forrige: databasedesign](../04-Database/README.md) |
[Neste: verktøyutvikling](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->