# Grunnleggende arkitekturkonsepter

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Dette er en arkitekturleksjon for den [delte appen](../solution/README.md),
ikke en ekstra, frittstående server.
Sett av 45–90 minutter, i tillegg til oppsett og nedlastinger. Les
[introduksjonen](../00-Introduction/README.md) først; den frakoblede øvelsen
krever også [oppsettet for løsningen](../solution/README.md#run-without-external-services).

## Læringsmål

- Analyser protokoll-, forretnings-, data- og infrastrukturlagene.
- Forklar ansvaret til hver komponent.
- Utform et relasjonelt skjema for flere leietakere.
- Implementer pooling og håndtering av ressursers levetid.
- Bruk mønstre for feilhåndtering og logging.
- Vurder avveininger i arkitekturen.

## Følg avhengighetsgrafen

| Fil | Ansvar | Les den for å forstå |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, verktøy, hovedkontroll, MRTR | Forespørselsgrenser |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Innstillinger, repository- og embedder-protokoller, faktiske adaptere | Ressursers levetid og SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Detaljhandelstabeller, nøkler, RLS og indekser | Dataintegritet |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Offisiell klient, eksplisitt oppdagelse og kall | Protokollflyt på vertsiden |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Innlesing av embedding-er kun for operatører | Skille mellom lese- og skrivetilgang |

`create_server(repository, embedder, principal)` setter sammen den offisielle SDK-en med
injiserte eksterne avhengigheter. Produksjonsmiljøet oppretter faktiske adaptere i
`dependencies`; tester oppretter falske adaptere i testpakken. Det finnes ingen produksjons-
miljøvariabel som deaktiverer sikkerheten eller bytter ut databasen med falske data.

Levetidshåndteringen i produksjon åpner en pool og en HTTP-klient én gang og lukker dem ved
avslutning. Hver databaseoperasjon henter sin egen tilkobling og transaksjon.
Ikke behold en tilkobling som er hentet ut av poolen, et butikkvalg eller et bearer-token på et
prosessglobalt objekt for «gjeldende bruker».

## Skill transportens levetid fra autorisasjon

Forespørsler i MCP 2026-07-28 er selvstendige. Gjenbruk av en HTTP-tilkobling eller en stdio-
pipe autentiserer ikke en ny operasjon. Den lokale prosessens principal
fastsettes av den betrodde operatøren, mens hvert verktøykall oppgir butikk- og
spørringsparametere.

Ved ekstern drift for flere brukere utleder du en principal fra et token som valideres på
**hver HTTP-forespørsel**, og bruker deretter denne forespørselsspesifikke principalen i den samme tjeneste-
grensen. Ikke gjør den `ALLOWED_STORES` klientstyrt, og ikke bruk en videresendt header
som identitet uten en beskyttet, autentisert avtale med en gateway.

Det er ikke nødvendig med et programhåndtak som går på tvers av kall for disse avgrensede spørringene. Hvis du
legger til paginering eller en rapportjobb, må du gjøre håndtaket eksplisitt, ugjennomsiktig, kortlivet,
tilbakekallelig og knyttet til den autentiserte kalleren, leietakeren, operasjonen og
normaliserte argumenter. Autoriser på nytt ved hvert oppslag. Et håndtak er ikke en bearer-
legitimasjon eller en tillatelse til å endre butikk.

## Utform databaselaget

Hver tabell som tilhører en leietaker, inkluderer `store_id`. Sammensatte fremmednøkler hindrer
at en ordrelinje i én butikk peker på et produkt eller salg i en annen butikk.
Spørringer inkluderer et eksplisitt butikkpredikat **og** bruker RLS som et ekstra forsvarslag.

`PostgresRepository.connection` åpner `transaction(readonly=True)` og kaller
`set_config('app.store_id', $1, true)`. Det siste `true` gjør konteksten
transaksjonslokal. Ved commit, rollback og avbrytelse må tilkoblingen alltid frigis
uten at neste kall får den forrige butikkens kontekst.

Kjøretidsrollen er ikke en tabelleier, superbruker eller `BYPASSRLS` rolle. Den har
bare SELECT-rettigheter. Poolen begrenser samtidige tilkoblinger til fem og
håndhever en tidsavbruddsgrense på ti sekunder for/setninger. Dette er eksempelverdier,
ikke universelle anbefalinger for dimensjonering.

## Velg nyttige feilmeldinger og telemetri

Forventede feil knyttet til inndata, autorisasjon og avhengigheter blir verktøyfeil,
ikke tomme, vellykkede rapporter. Database-/og leverandørdetaljer vises i operatørens
diagnostikk bare som rensede feiltyper. Verktøynavn og forløpt tid er
trygge operasjonelle etiketter; rå forespørsler, SQL-verdier, token og kundedata
er det ikke.

Rapportverktøyet skriver et renset antall rader til stderr gjennom Pythons
`logging` modul. Det sender ikke MCP-loggvarsler: protokollogging
(`logging/setLevel`, `notifications/message`) er avviklet i 2026-07-28, så
eksemplet er ikke avhengig av SDK-ens avviklede loggehjelper. En forespørsel som
oppgir `io.modelcontextprotocol/logLevel` metadata-nøkkelen, mottar likevel ingen
protokolloggvarsler. Operatørlogger skrives til stderr, slik at stdout fortsatt inneholder MCP
JSON-RPC.

## Øvelse

Kjør [den frakoblede testpakken](../solution/README.md#run-without-external-services).
Følg én vellykket rapport og én databasefeil gjennom kildekoden og
testene. Tegn deretter din egen laggrense for en ekstern, tokenautentisert
principal uten å endre repository-grensesnittet.

Sammenlign et RLS-design med delt skjema med separate databaser per leietaker. Drøft
antall tilkoblinger, migreringer, gjenoppretting fra sikkerhetskopier, operatørfeil og skadeomfang.
Forklar hvorfor tvungne indeksskanninger eller en større pool uten målinger
kan forverre ytelsen.

Kontroller svaret ditt: En butikkinnstilling som er lokal for transaksjonen, avsluttes med transaksjonen,
mens poolen kan gjenbruke tilkoblingen. En separat database per leietaker gir
en annen isolasjonsgrense, men krever mer arbeid med klargjøring og migrering.

## Dette har du lært

Del infrastruktur, ikke implisitt brukerautoritet.
[Forrige: introduksjon](../00-Introduction/README.md) |
[Neste: sikkerhet og flere leietakere](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->