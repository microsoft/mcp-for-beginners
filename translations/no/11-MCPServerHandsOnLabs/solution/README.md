# Database- og gjenfinningsløsning for detaljhandel

Denne leksjonen er rettet mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk **CPython 3.13.17**, **mcp 2.3.0**, og den valgfrie **Inspector 2.18.0**.
Dette er den felles kjørbare appen for
[alle de 13 labøvelsene i modul 11](../README.md). Begynn med
[introduksjonen](../00-Introduction/README.md), og bruk deretter denne veiledningen til oppsettet.
Labøvelsene tar 45–90 minutter hver, utenom oppsett, nedlastinger og klargjøring.

## Dette skal du bygge

Appen tilbyr skrivebeskyttede verktøy for helsestatus, skjema, salgsoppsummering, semantisk/hybridsøk
og anbefalinger. Serveren bruker den offisielle `MCPServer` ruteren.
Klienter utfører eksplisitt oppdagelse med `mode="2026-07-28"`. Manglende butikkvalg
bruker en forespørsel med flere tur-retur-runder (MRTR): serveren ber om inndata, og klienten
prøver på nytt med svaret. Tester undersøker fullførte resultater og resultater som krever inndata
på den faktiske stdio-forbindelsen.

Produksjonsmiljøet bruker PostgreSQL/pgvector og Azure OpenAI i Microsoft Foundry.
Tester erstatter bare disse eksterne grensene via konstruktørinjeksjon.
Det finnes ingen bryter for å slå på produksjonsmocker, ingen reserve for falske vektorer, ingen vilkårlig SQL-funksjon
og ingen uautentisert HTTP-lytter.

## Kjør uten eksterne tjenester

Fra rotmappen til repositoriet i PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Bekreft at Python rapporterer `3.13.17`. På macOS/og Linux bytter du ut
`.venv/bin/python` og bruker tilsvarende skallsyntaks.

Testkravene omfatter kjøretidskravene. Alle direkte kjøretidsavhengigheter
er låst til bestemte versjoner i [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testkravene
installerer også en PostgreSQL-parser for SQL-syntakskontroller. Ingen skyinnlogging,
database, Docker-demon, betalingstjeneste eller skrivebordsvert er nødvendig.

En manglende `TEST_DATABASE_URL` gir én tydelig melding om at testen mot live-databasen hoppes over. En
vellykket frakoblet kjøring har ingen mislykkede tester; dette hoppet verifiserer ikke RLS.
De frakoblede falske implementasjonene er kun testkode i `tests/fakes.py` og
`tests/stdio_server.py`; ikke start disse som produksjonsserveren din.

## Konfigurer den virkelige appen

Se gjennom [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Kopier den lokalt om du vil, men merk at
Python ikke laster `.env` automatisk. Oppgi verdiene via skallet ditt
eller verten. Ikke sjekk inn utfylte tilkoblingsstrenger eller token.

| Innstilling | Betydning |
| --- | --- |
| `DATABASE_URL` | Begrenset, passordbeskyttet asyncpg-DSN for PostgreSQL; ikke en/innlogging for superbruker |
| `ALLOWED_STORES` | Kommaseparerte butikk-ID-er valgt av den betrodde lokale operatøren, for eksempel `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Valgfritt fram til søke/innlasting: HTTPS-ressursendepunkt uten prosjektbane |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Navnet på den faktiske, kompatible innebyggingsdistribusjonen din |
| `EMBEDDING_DIMENSIONS` | `1536`, i samsvar med skjemaet og adapteren |
| `INGEST_DATABASE_URL` | Operatørens DSN for innlasting; skal aldri oppgis til en MCP-vert |
| `TEST_DATABASE_URL` | Valgfri, forhåndsutfylt engangsdatabase med begrenset runtime-innlogging |

Dette er en **lokal tillitsgrense for stdio**. Ikke godta `ALLOWED_STORES` fra
verktøykallere, klientmetadata eller ubekreftede HTTP-headere. For ekstern/flerbruker
betjening må du fullføre [den ekstra autorisasjonsutformingen](../02-Security/README.md)
før du eksponerer en lytter.

## Klargjør PostgreSQL

Bruk en ny, dedikert engangsdatabase med pgvector tilgjengelig og passende
passord-,/TLS- og/nettverkskonfigurasjon. Bruk klargjøringsoperatørens konto til å kjøre
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) én gang, og deretter [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Følg [databaseøvelsen](../04-Database/README.md) for trinnene for rolle- og/passordoppsett.

Skjemaet oppretter en `mcp_reader` rolle med bare SELECT-rettigheter og tvinger fram RLS på alle leier
tabellene. Gi appen en separat innlogging uten eierrettigheter som arver denne rollen. Gi den aldri
superbrukerrettigheter, `BYPASSRLS`, skrivetillatelser eller rett til å opprette vilkårlige skjemaer.
Oppstarten avviser åpenbare omgåelsesroller; databasetilgangene og/eierskapet trenger fortsatt
gjennomgang fra operatøren og verifisering mot en live-database.

Frødataene er syntetiske, og totalsummene er kjente: omsetningen for regnjakker i Seattle er
`"160.00"` for to enheter; omsetningen for hagehansker i Redmond er `"36.00"` for tre.
Det opprettes ingen innebygginger i frøskriptet.

## Kjør mot reelle avhengigheter

Med `DATABASE_URL` og `ALLOWED_STORES=seattle` oppgitt, kjør:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Skriv inn hele runtime-DSN-en ved den maskerte ledeteksten, for eksempel
`postgresql://zava_app:<password>@<host>:5432/zava_lab` med ditt faktiske
passord og vert. Prosentkod reserverte tegn i passordet
slik PostgreSQL-tilkoblings-URI-er krever. Ikke lim inn legitimasjon i en versjonskontrollert
fil eller sak.
Den resulterende miljøvariabelen kan leses av denne prosessen og dens
underprosesser; bruk en betrodd terminal, og fjern den når du er ferdig med
`Remove-Item Env:DATABASE_URL`.

Klienten bruker Python fra dette miljøet til å starte `server.py`, utfører eksplisitt
oppdagelse og ber om salgsrapporten for Seattle. Vertskommandoen for selve
serveren er `python server.py` med dette virtuelle miljøet.
Den venter på MCP-stdio-inndata; dette er ikke en nettleser-URL.

Bare søk og innlasting krever Foundry-konfigurasjon. Bruk
[søkeøvelsen](../07-Semantic-Search/README.md) for å gi den separate leverandør
identiteten tilgang, generere ekte vektorer med `python ingest.py`og sammenligne resultater for
semantisk søk,/hybridsøk og/anbefalinger. En modellendring krever kompatibel
ny innlasting i stedet for å blande vektorrom.

## Verifiser isolering i ekte PostgreSQL

Sett `TEST_DATABASE_URL` til den begrensede runtime-innloggingen for den allerede forhåndsutfylte
dedikerte databasen. Kjør deretter fra `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Angi først `DATABASE_URL` med den maskerte ledeteksten ovenfor. Live-testen trenger
tillatelse til å få tilgang til begge forhåndsutfylte butikker, så bruk den begrensede databaseinnloggingen
fra lab 04, ikke en innlogging for klargjøring. Fjern begge miljøvariablene når
du er ferdig med live-øvelsene.

Testen klargjør ikke/sletter ikke databaser, oppretter ikke roller og distribuerer ingenting.
Den kontrollerer reell RLS-avvisning uten kontekst, begge butikkene på en gjenbrukt tilkobling,
samtidige operasjoner, opprydding etter tilbakerulling og avvisning av skriving. Uten DSN-en
hopper pytest over disse kontrollene; mocker dokumenterer ikke reell RLS-atferd.

## Dette har du lært

Én helhetlig app kan lære bort protokollruting, trygg databasetilgang, gjenfinning
og driftsmessige grenser uten å gjenta ufullstendige kodeeksempler.
Gå tilbake til [leksjonsoversikten](../README.md) eller start med
[introduksjonen](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->