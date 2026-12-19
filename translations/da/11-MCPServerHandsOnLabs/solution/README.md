# Løsning til detailhandelsdatabase og informationssøgning

Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug **CPython 3.13.17**, **mcp 2.3.0**, og valgfri **Inspector 2.18.0**.
Dette er den fælles app, der kan køres, til
[alle 13 øvelser i modul 11](../README.md). Begynd med
[introduktionen](../00-Introduction/README.md), og brug derefter denne vejledning til opsætningen.
Øvelserne tager hver 45–90 minutter, eksklusive opsætning, downloads og klargøring.

## Det skal du bygge

Appen stiller skrivebeskyttede værktøjer til sundhedstjek, skema, salgsoversigt, semantisk/hybrid søgning,
og anbefalinger til rådighed. Serveren bruger den officielle `MCPServer` router.
Klienter finder eksplicit frem til værktøjer med `mode="2026-07-28"`. Hvis der ikke vælges en butik,
bruges en anmodning med flere rundture (MRTR): serveren beder om input, og klienten
forsøger igen med svaret. Testene undersøger resultater med afsluttet og påkrævet input
på den faktiske stdio-ledning.

Produktionsmiljøet bruger PostgreSQL/pgvector og Azure OpenAI i Microsoft Foundry.
Testene erstatter kun disse eksterne grænser via konstruktørinjektion.
Der er ingen mock-kontakt til produktion, ingen falsk vektorfallback, intet vilkårligt SQL-værktøj
og ingen HTTP-lytter uden godkendelse.

## Kør uden eksterne tjenester

Fra rodmappen i repository'et i PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Kontrollér, at Python rapporterer `3.13.17`. På macOS/og Linux skal du erstatte med
`.venv/bin/python` og den tilsvarende shell-syntaks.

Testkravene omfatter kørselskravene. Alle direkte kørselsversioner
er fastlåst i [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testkravene
installerer også en PostgreSQL-parser til kontrol af SQL-syntaks. Der kræves ikke cloud-login,
database, Docker-daemon, betalt tjeneste eller skrivebordsvært.

Hvis `TEST_DATABASE_URL` mangler, giver det ét tydeligt spring over af testen med live-database. En
vellykket offlinekørsel har ingen fejlede tests; det oversprungne trin kontrollerer ikke RLS.
Offline-fakes er udelukkende testkode i `tests/fakes.py` og
`tests/stdio_server.py`; start dem ikke som din produktionsserver.

## Konfigurér den rigtige app

Gennemgå [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Kopiér den lokalt, hvis det er nyttigt, men bemærk, at
Python ikke indlæser `.env` automatisk. Angiv værdierne via din shell
eller vært. Indsend aldrig udfyldte forbindelsesstrenge eller tokens.

| Indstilling | Betydning |
| --- | --- |
| `DATABASE_URL` | Begrænset, adgangskodebeskyttet asyncpg-DSN til PostgreSQL; ikke et login som/superbruger til klargøring |
| `ALLOWED_STORES` | Kommaseparerede butiks-id'er, der vælges af den betroede lokale operatør, for eksempel `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Valgfri indtil søgning/kræver indlæsning: HTTPS-ressourceendpoint uden en projektsti |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Navnet på din faktiske kompatible embedding-udrulning |
| `EMBEDDING_DIMENSIONS` | `1536`, der matcher skema og adapter |
| `INGEST_DATABASE_URL` | DSN til indlæsning, kun for operatøren; må aldrig angives til en MCP-vært |
| `TEST_DATABASE_URL` | Valgfri, forhåndsindlæst engangsdatabase med begrænset runtime-login |

Dette er en **lokal tillidsgrænse for stdio**. Acceptér ikke `ALLOWED_STORES` fra
værktøjskaldere, klientmetadata eller HTTP-headere, der ikke er verificeret. For fjernbaseret/betjening med flere brugere
skal du færdiggøre [det supplerende design for autorisation](../02-Security/README.md)
før du eksponerer en lytter.

## Klargør PostgreSQL

Brug en ny, dedikeret engangsdatabase med pgvector til rådighed og passende
adgangskode-/TLS-/netværkskonfiguration. Anvend som klargøringsoperatør
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) én gang og derefter [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Følg [databaseøvelsen](../04-Database/README.md) for trin til/adgangskode for rollen.

Skemaet opretter en rolle med kun SELECT-adgang `mcp_reader` og gennemtvinger RLS på alle lejertabeller. Giv appen et separat login, der ikke er ejer, og som arver denne rolle. Tildel den aldrig
superbrugerrettigheder,
skrive- `BYPASSRLS`rettigheder eller adgang til vilkårlig oprettelse af skemaer.
Opstart afviser roller med åbenlyse muligheder for at omgå kontroller; databasetilladelser og/ejerskab kræver stadig
operatørgennemgang og live-verificering.

Testdataene er syntetiske og har kendte totaler: Omsætningen fra regnjakker i Seattle er
`"160.00"` for to enheder; omsætningen fra havehandsker i Redmond er `"36.00"` for tre.
Der opfindes ingen embeddings i seed-scriptet.

## Kør mod rigtige afhængigheder

Når `DATABASE_URL` og `ALLOWED_STORES=seattle` er angivet, skal du køre:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Indtast den fulde runtime-DSN ved den maskede prompt, for eksempel
`postgresql://zava_app:<password>@<host>:5432/zava_lab` med din faktiske
adgangskode og vært. Procentkod reserverede tegn i adgangskoden
efter behov for PostgreSQL-forbindelses-URI'er. Indsæt ikke legitimationsoplysninger i en fil, der spores,
eller i en sag.
Den resulterende miljøvariabel kan læses af denne proces og dens
underordnede processer; brug en betroet terminal, og ryd den, når du er færdig med
`Remove-Item Env:DATABASE_URL`.

Klienten bruger Python fra dette miljø til at starte `server.py`, finder eksplicit
værktøjer og anmoder om salgsrapporten for Seattle. Værtskommandoen til
selve serveren er `python server.py` med dette virtuelle miljø.
Den venter på MCP-stdio-input; det er ikke en browser-URL.

Kun søgning og indlæsning kræver Foundry-konfiguration. Brug
[søgeøvelsen](../07-Semantic-Search/README.md) til at give den separate udbyder-
identitet adgang, generere rigtige vektorer med `python ingest.py`, og sammenligne
semantiske/hybride/og anbefalingsresultater. En modelændring kræver kompatibel
genindlæsning frem for sammenblanding af vektorrum.

## Verificér reel PostgreSQL-isolation

Indstil `TEST_DATABASE_URL` til det begrænsede runtime-login for den allerede seedede
dedikerede database. Kør derefter fra `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Angiv først `DATABASE_URL` med prompten, der er maskeret ovenfor. Live-testen kræver
tilladelse til at tilgå begge seedede butikker, så brug det begrænsede databaselogin
fra lab 04, ikke et klargøringslogin. Ryd begge miljøvariabler, når
du er færdig med liveøvelserne.

Testen klargør ikke/databaser, sletter dem, opretter roller eller udruller noget.
Den kontrollerer reel RLS-afvisning uden kontekst, begge butikker på en genbrugt forbindelse,
samtidige handlinger, oprydning efter rollback og afviste skrivninger. Uden DSN'en
springer pytest disse kontroller over; mocks fastslår ikke reel RLS-adfærd.

## Det har du lært

Én sammenhængende app kan lære dig protokolrouting, sikker databaseadgang, informationssøgning
og operationelle grænser uden at gentage ufuldstændige kodestumper.
Vend tilbage til [lektionsoversigten](../README.md) eller begynd på
[introduktionen](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->