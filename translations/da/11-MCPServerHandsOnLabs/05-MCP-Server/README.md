# Implementering af MCP-server

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Den [fælles kildekode](../../../../11-MCPServerHandsOnLabs/solution/server.py) bruger det officielle SDK's
højniveau- `MCPServer` klasse.
Afsæt 45–90 minutter, eksklusive opsætning. Gennemfør [lab 04](../04-Database/README.md)
og konfigurér det begrænsede databaselogin for at køre den rigtige klient. De
offline-protokoltest kræver kun [lokal opsætning](../solution/README.md#run-without-external-services).

## Læringsmål

- Byg en velstruktureret MCP-server med det aktuelle officielle SDK.
- Integrér forbindelsespooling og eksplicit fejlhåndtering.
- Opret værktøjer til introspektion af skemaet og udførelse af forespørgsler.
- Begræns RLS-konteksten til én enkelt operation.
- Tilføj sundhedstjek og observerbarhed.
- Test lokalt, og tilslut en kompatibel VS Code-vært.

## Gennemgå kompositionsrødderne

Den [serverfabrik](../../../../11-MCPServerHandsOnLabs/solution/server.py) accepterer en `Repository`, en
`Embedder`og en betroet `Principal`. Den registrerer fem værktøjer i en fast rækkefølge.
Produktions- `main` opretter disse afhængigheder inden for SDK'ets livscyklus;
testene injicerer eksterne grænser, men bruger stadig den rigtige SDK-router.

De to centrale importer, kopieret fra den testede kildekode, er:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` er afgrænset til en enkelt anmodning. Den giver aktuelle protokolmetadata og MRTR
input-svar. Den er ikke et sted at gemme en brugers/valg af lager til fremtidige
kald, og dens hjælpere til protokollens lognotifikationer er forældede i
2026-07-28; log i stedet via Pythons `logging` modul til stderr.

`dependencies` i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) åbner og lukker asyncpg-
poolen, Entra-legitimationsoplysningerne og HTTP-klienten. Opstart afviser superbruger- og
`BYPASSRLS` runtime-roller. Følg [lab 04](../04-Database/README.md) for at sikre, at
rollen også er ikke-ejer og kun har de tilsigtede rettigheder.

## Find funktioner, før du kalder værktøjer

Kør [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), ikke en forældet initialiseringssekvens.
Den bruger `Client(..., mode="2026-07-28")` og sender eksplicit
`client.session.send_discover("2026-07-28")` før `client.call_tool`.
Den validerer svaret med `types.DiscoverResult.model_validate`, overtager
dette resultat og kontrollerer, at `client.session.protocol_version` er `2026-07-28`.
I SDK 2.3.0 indlæser fast tilstand syntetisk funktionsopdagelse på forhånd: Et kald til
`client.session.discover()` alene kan returnere denne cache uden at kontakte
serveren. Når anmodningen sendes eksplicit, fastslås det, at serveren faktisk understøtter det.

SDK'et opretter reserverede metadata for hver anmodning og serialiserer Python-
snake_case felter til protokolnavne. Vellykkede svar på ledningen indeholder
`resultType: "complete"`; MRTR-svar indeholder `resultType: "input_required"`.
Ikke-understøttede versioner afvises med `-32022`, som observeret af wire-testen.

Tilføj ikke indstillinger for initialisering af forbindelses-/sessioner. Lager- og datoparametre
hører til den enkelte anmodning. Appen bruger bevidst stdio til en lokal øvelse;
remote Streamable HTTP kræver en separat
[autoriseringsgrænse](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Kør applikationen

Gennemfør [opsætningen](../solution/README.md) og klargør først en database.
Fra `solution`, med betroede miljøværdier angivet:

```powershell
.\.venv\Scripts\python.exe client.py
```

Dette starter serveren som en underproces, finder dens funktioner og anmoder om
Seattle-rapporten for `[2026-01-01, 2027-01-01)`. Med de syntetiske seed-data
indeholder rapporten Rain jacket, to enheder og en omsætning på `"160.00"`. Fejl får
klienten til at fejle i stedet for at udskrive et tomt "vellykket" resultat.

Hvis en anden vært skal starte processen, skal du konfigurere den til at køre `server.py`
med det samme virtuelle miljø. Udskriv ikke bannere eller diagnostiske
data manuelt til stdout; stdio-transporten bruger stdout. Logning bruger stderr.

## Undersøg sundhedstilstand og fejl

`health(store_id)` godkender lageret og kontrollerer databasen via samme
transaktionsafgrænsede sti som dataværktøjerne. Det er ikke et offentligt, uautentificeret
administrationsendepunkt. `schema(store_id)` returnerer tabel-/kolonnemetadata
som er synlige for den begrænsede rolle, ikke indholdet af kunderegistrene.

Kør offline-protokoltestene, før du tilslutter eksterne tjenester:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testene udfører hvert værktøj via officiel SDK-routing og kontrollerer den rå
stdio-protokol uafhængigt. De certificerer ikke, at en aktiv database er klar.

## Afprøv

Spor `sales_summary` decoratoren, skemaet, argumentvalideringen, principal-
kontrollen, repository-kaldet og det serialiserede resultat. Kør `solution`, og kør
den eksisterende test af ugyldige anmodninger:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Undersøg dens testtilfælde for datointerval, og bekræft, at testen kontrollerer, at ingen afhængigheder kaldes.
Sammenlign en værktøjsfejl med en protokolfejl for en ikke-understøttet version.

Kontrollér din forståelse: Et ugyldigt datointerval er en værktøjsfejl; en ikke-understøttet
protokolversion afvises ved protokolgrænsen med `-32022`.

## Det har du lært

SDK'et leverer protokolmekanikken; applikationskoden leverer afgrænsede
operationer og autorisering. [Forrige: databasedesign](../04-Database/README.md) |
[Næste: udvikling af værktøjer](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->