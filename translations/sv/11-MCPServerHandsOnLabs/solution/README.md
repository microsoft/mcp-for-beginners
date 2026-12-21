# Lösning för detaljhandelsdatabas och informationssökning

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd **CPython 3.13.17**, **mcp 2.3.0**, och valfritt **Inspector 2.18.0**.
Det här är den gemensamma körbara appen för
[alla 13 laborationer i modul 11](../README.md). Börja med
[introduktionen](../00-Introduction/README.md), och använd sedan den här guiden för konfigurationen.
Laborationerna tar 45–90 minuter vardera, exklusive konfiguration, nedladdningar och etablering av resurser.

## Det här ska du bygga

Appen tillhandahåller skrivskyddade verktyg för hälsokontroll, schema, försäljningssammanfattningar, semantisk/hybridsökning och
rekommendationer. Servern använder den officiella `MCPServer` routern.
Klienter gör uttryckligen upptäckten med `mode="2026-07-28"`. Om inget butiksval anges
används en begäran med flera tur-och-retur-resor (MRTR): servern ber om indata och klienten
försöker igen med svaret. Tester granskar slutförda resultat och resultat som kräver indata
på den faktiska stdio-tråden.

Produktionsmiljön använder PostgreSQL/pgvector och Azure OpenAI i Microsoft Foundry.
Tester ersätter endast dessa externa gränser genom konstruktorinjektion.
Det finns ingen växel för att aktivera produktionsmockar, ingen reservlösning med falska vektorer, inget verktyg för godtycklig SQL
och ingen oautentiserad HTTP-lyssnare.

## Kör utan externa tjänster

Från arkivets rotkatalog i PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Kontrollera att Python rapporterar `3.13.17`. På macOS/och
`.venv/bin/python` ersätter du med motsvarande syntax för skalet.

Testkraven omfattar körningskraven. Alla direkta körningsversioner
är låsta i [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testkraven
installerar också en PostgreSQL-parser för syntaxkontroller av SQL. Ingen molninloggning,
databas, Docker-daemon, betaltjänst eller skrivbordsvärd krävs.

Om en `TEST_DATABASE_URL` saknas hoppas ett test av den aktiva databasen över med ett tydligt meddelande. En
lyckad offlinekörning har inga misslyckade tester; det överhoppade testet verifierar inte RLS.
Offline-dubbelgångarna är testkod som endast används i `tests/fakes.py` och
`tests/stdio_server.py`; starta inte dessa som produktionsserver.

## Konfigurera den riktiga appen

Granska [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Kopiera den lokalt om det är praktiskt, men tänk på att
Python inte läser in den `.env` automatiskt. Ange värdena via skalet
eller värdmiljön. Checka aldrig in ifyllda anslutningssträngar eller token.

| Inställning | Betydelse |
| --- | --- |
| `DATABASE_URL` | Begränsad, lösenordsskyddad asynkron PostgreSQL-DSN; inte en inloggning för/superanvändare med rätt att etablera resurser |
| `ALLOWED_STORES` | Kommaseparerade butiks-ID:n som valts av den betrodda lokala operatören, till exempel `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Valfritt fram till sökning/inläsning: HTTPS-resursslutpunkt utan projektsökväg |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Namnet på din faktiska kompatibla inbäddningsdistribution |
| `EMBEDDING_DIMENSIONS` | `1536`, som matchar schemat och adaptern |
| `INGEST_DATABASE_URL` | DSN för operatörens inläsning; lämnas aldrig till en MCP-värd |
| `TEST_DATABASE_URL` | Valfri, förifylld engångsdatabas som kan kastas, med den begränsade körningsinloggningen |

Det här är en **lokal förtroendegräns för stdio**. Acceptera inte `ALLOWED_STORES` från
verktygsanropare, klientmetadata eller overifierade HTTP-huvuden. För/fleranvändarbaserad
drift ska du slutföra [den kompletterande utformningen av auktoriseringen](../02-Security/README.md)
innan du exponerar en lyssnare.

## Etablera PostgreSQL

Använd en ny, separat databas som kan kastas, med pgvector tillgängligt och lämplig
lösenords-/TLS- och/nätverkskonfiguration. Tillämpa
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) en gång som etableringsoperatör och därefter [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Följ [databasenlaborationen](../04-Database/README.md) för stegen för/rollens lösenord.

Schemat skapar en roll med enbart SELECT-behörighet och aktiverar RLS med tvång för alla `mcp_reader` tabeller med hyresgästdata. Ge appen en separat inloggning som inte äger objekten och som ärver den här rollen. Ge den aldrig
behörighet som superanvändare,
skrivbehörighet `BYPASSRLS`eller rätt att skapa godtyckliga scheman.
Starten vägras för roller som uppenbart kringgår skyddet; databasbehörigheter/och ägarskap behöver fortfarande
granskas av operatören och verifieras i den aktiva miljön.

Testdata är syntetiska och har kända summor: intäkterna från regnjackor i Seattle är
`"160.00"` för två enheter; intäkterna från trädgårdshandskar i Redmond är `"36.00"` för tre.
Inga inbäddningar hittas på i skriptet för testdata.

## Kör med riktiga beroenden

När `DATABASE_URL` och `ALLOWED_STORES=seattle` har angetts kör du:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Ange hela körnings-DSN:en vid den maskerade prompten, till exempel
`postgresql://zava_app:<password>@<host>:5432/zava_lab` med ditt faktiska
lösenord och din värd. Procentkoda reserverade tecken i lösenordet
enligt kraven för PostgreSQL-anslutnings-URI:er. Klistra inte in autentiseringsuppgifter i en versionshanterad
fil eller ett ärende.
Den resulterande miljövariabeln kan läsas av den här processen och dess
underordnade processer; använd en betrodd terminal och rensa den när du är klar med
`Remove-Item Env:DATABASE_URL`.

Klienten använder Pythontolken i den här miljön för att starta `server.py`och utför uttryckligen
upptäckt och begär Seattle-rapporten om försäljning. Värdkommandot för
själva servern är `python server.py` med den här virtuella miljön.
Den väntar på MCP-indata via stdio; det är inte en webbläsar-URL.

Endast sökning och inläsning kräver Foundry-konfiguration. Använd
[söklaborationen](../07-Semantic-Search/README.md) för att ge den separata leverantörs-
identiteten åtkomst, skapa riktiga vektorer med `python ingest.py`och jämföra
semantiska/hybrid- och/rekommendationsresultat. Ett modellbyte kräver kompatibel
ny inläsning i stället för att blanda vektorrum.

## Verifiera isolering i riktig PostgreSQL

Ange `TEST_DATABASE_URL` för den begränsade körningsinloggningen till den redan förifyllda
separata databasen. Kör sedan från `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Ange först `DATABASE_URL` med den maskerade prompten ovan. Det aktiva testet kräver
behörighet att komma åt båda förifyllda butikerna, så använd den begränsade databasens inloggning
från laboration 04, inte en inloggning för etablering. Rensa båda miljövariablerna när
du har slutfört de aktiva övningarna.

Testet etablerar inte/tar bort databaser, skapar roller eller distribuerar något.
Det kontrollerar att riktig RLS nekar åtkomst utan kontext, båda butikerna på en återanvänd anslutning,
samtidiga åtgärder, upprensning efter återställning och nekade skrivningar. Utan DSN:en
hoppar pytest över dessa kontroller; mockar bekräftar inte verkligt RLS-beteende.

## Det här har du lärt dig

En sammanhängande app kan lära ut protokollroutning, säker databasåtkomst, informationssökning
och operativa gränser utan att duplicera ofullständiga kodexempel.
Gå tillbaka till [lektionsöversikten](../README.md) eller börja med
[introduktionen](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->