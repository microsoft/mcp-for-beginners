# Grundläggande arkitekturkoncept

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfri Inspector **2.18.0**.
Det här är en arkitekturlektion för [den delade appen](../solution/README.md),
inte en andra fristående server.
Avsätt 45–90 minuter, exklusive installation och nedladdningar. Läs
[introduktionen](../00-Introduction/README.md) först; offlineövningen
kräver också [konfigurationen av lösningen](../solution/README.md#run-without-external-services).

## Lärandemål

- Analysera protokoll-, verksamhets-, data- och infrastrukturlagren.
- Förklara varje komponents ansvar.
- Utforma ett relationsschema med flera tenants.
- Implementera hantering av anslutningspooler och resurslivslängd.
- Tillämpa mönster för felhantering och loggning.
- Utvärdera arkitektoniska avvägningar.

## Följ beroendegrafen

| Fil | Ansvar | Läs den för att förstå |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, verktyg, principal-kontroller, MRTR | Gränser för begäranden |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Inställningar, repository- och embedder-protokoll, verkliga adaptrar | Resurslivslängd och SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Butikstabeller, nycklar, RLS och index | Dataintegritet |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Officiell klient, explicit upptäckt och anrop | Protokollflödet på värdsidan |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Inläsning av embeddings, endast för operatörer | Åtskillnad mellan läs- och skrivbehörighet |

`create_server(repository, embedder, principal)` sammansätter den officiella SDK:n med
injekterade externa beroenden. I produktion skapas verkliga adaptrar i
`dependencies`; tester skapar testdubletter i testpaketet. Det finns ingen
miljövariabel i produktion som inaktiverar säkerheten eller ersätter databasen med fejkdata.

Produktionslivscykeln öppnar en anslutningspool och en HTTP-klient en gång och stänger dem vid
avstängning. Varje databasåtgärd hämtar en egen anslutning och transaktion.
Lagra aldrig en utcheckad anslutning, ett butiksval eller en bearer-token i ett
processglobalt objekt för ”aktuell användare”.

## Skilj transportens livslängd från behörighet

Begäranden enligt MCP 2026-07-28 är fristående. Att återanvända en HTTP-anslutning eller en stdio-
kanal autentiserar inte en ny åtgärd. Den lokala processens principal är
fastställd av dess betrodda operatör, medan varje verktygsanrop skickar med sin butik och sina
frågeparametrar.

För fjärranvändning med flera användare ska en principal härledas från en token som valideras vid
**varje HTTP-begäran**, och använd sedan den begärandespecifika principalen i samma tjänste-
gräns. Gör den inte `ALLOWED_STORES` klientstyrd och använd inte en vidarebefordrad header
som identitet utan ett skyddat, autentiserat gateway-kontrakt.

Det behövs inget programhandtag som delas mellan anrop för dessa avgränsade frågor. Om du
lägger till sidindelning eller ett rapportjobb ska handtaget vara explicit, ogenomskinligt, ha kort livslängd,
kunna återkallas och vara knutet till den autentiserade anroparen, tenanten, åtgärden och de
normaliserade argumenten. Auktorisera om vid varje uppslagning. Ett handtag är inte en bearer-
autentiseringsuppgift eller en behörighet att byta butik.

## Utforma databaslagret

Varje tenantägd tabell innehåller `store_id`. Sammansatta främmande nycklar hindrar
att en radpost i en butik pekar på en produkt eller försäljning i en annan butik.
Frågor innehåller ett uttryckligt butiksfilter **och** använder RLS som ett extra skyddslager.

`PostgresRepository.connection` öppnar `transaction(readonly=True)` och anropar
`set_config('app.store_id', $1, true)`. Det sista `true` gör kontexten
transaktionslokal. Genomförande, återställning och avbrytning måste alla frigöra
anslutningen utan att lämna kvar nästa anropares butik på den.

Körtidsrollen är inte tabellägare, superanvändare eller en `BYPASSRLS` roll. Den har
endast SELECT-behörigheter. Poolen begränsar samtidiga anslutningar till fem och
tio sekunders/timeout för instruktioner. Det här är exempelvärden,
inte allmänna råd om dimensionering.

## Välj användbara fel och telemetri

Förväntade fel i indata, auktorisering och beroenden blir verktygsfel,
inte tomma rapporter som ser lyckade ut. Databas-/och leverantörsdetaljer visas endast i operatörsdiagnostik som sanerade
feltyper. Verktygsnamn och förfluten tid är
säkra driftetiketter; råa prompter, SQL-värden, token och kundrader
är det inte.

Rapportverktyget skriver ett sanerat radantal till stderr via Pythons
`logging` modul.
(`logging/setLevel`, `notifications/message`) är föråldrad i 2026-07-28, så
exemplet är inte beroende av SDK:ns föråldrade loggningshjälpfunktion. En begäran som
skickar med nyckeln `io.modelcontextprotocol/logLevel` för metadata får ändå ingen
protokolloggavisering. Operatörsloggar skrivs till stderr så att stdout förblir MCP
JSON-RPC.

## Övning

Kör [offline-testsviten](../solution/README.md#run-without-external-services).
Följ en lyckad rapport och ett databasfel genom källkoden och
testerna. Rita sedan upp din egen lagergräns för en fjärransluten, tokenautentiserad
principal utan att ändra repository-gränssnittet.

Jämför en RLS-utformning med ett delat schema med separata databaser per tenant. Diskutera
antal anslutningar, migreringar, återställning från säkerhetskopior, operatörsmisstag och
sprängradie. Förklara varför framtvingade indexgenomsökningar eller en större anslutningspool utan mätningar
kan försämra prestandan.

Kontrollera ditt svar: en butiksinställning som gäller lokalt för transaktionen upphör när transaktionen avslutas,
medan poolen kan återanvända anslutningen. En separat databas per tenant ger
en annan isoleringsgräns men innebär mer arbete med etablering och migreringar.

## Det här har du lärt dig

Dela infrastruktur, inte underförstådd användarbehörighet.
[Föregående: introduktion](../00-Introduction/README.md) |
[Nästa: säkerhet och flera tenants](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->