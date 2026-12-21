# Testning och felsökning

Den här lektionen riktar sig till [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Katalogen [med tester](../../../../11-MCPServerHandsOnLabs/solution/tests) är körbar källkod, inte pseudokod.
Avsätt 45–90 minuter, exklusive installation. Slutför
[verktygsutvecklingen](../06-Tools/README.md) och
[offlineinstallationen](../solution/README.md#run-without-external-services).
De aktiva kontrollerna av databasen och providern kräver de valfria tjänsterna i labb 04
och 07; du kan ändå slutföra offlineflödet utan dem.

## Lärandemål

- Implementera enhets- och integrationstestsviter.
- Välj lämpliga gränser för tester av verktyg/databaser
- Felsök fel i protokollet, applikationen, databasen och providern.
- Validera prestanda under realistisk belastning.
- Övervaka resultat med användbar telemetri.
- Automatisera deterministiska kontroller i CI.

## Kör offline-testsviten

Kör `solution`, efter installation av `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testfil | Belägg | Fastställer inte |
| --- | --- | --- |
| `test_protocol.py` | Verklig officiell klient/serverroutning, alla verktyg, deterministisk listordning, MRTR, validering, nekade lagringar, beroendefel | Körning av databaspolicy |
| `test_stdio.py` | Verklig JSON-RPC-transport via underprocess, upptäckt, `resultType`, versionsfel, fel vid saknad resurs, MRTR, stderr-loggning utan protokollbaserade loggaviseringar | HTTP-auktorisering eller värdinteroperabilitet |
| `test_database.py` | Transaktionslokala inställningar, parameterbindning, återställning/utgivningskontrakt | RLS-tillämpning av PostgreSQL |
| `test_embeddings.py` | Verklig HTTP-klient med en injicerad transport, distributionens/innehåll/målgruppskontrakt, providerfel | En aktiv Foundry-begäran |
| `test_documents.py` | Aktuella målsatser, Python/SQL-syntax, JSON-strukturer, källutdrag, lokala länkar | Moln/beteende vid körning av konfiguration |
| `test_live_database.py` | Verklig RLS med begränsad roll och återanvändning av anslutningspool när det är konfigurerat | Moln-HA eller produktionsskala |

Testdubblorna implementerar de externa lagrings- och/providergränssnitten. Appen
innehåller inget mockläge eller någon förbikopplingsflagga. Trådharnessen kör en testbaserad
kompositionsrot med samma verktygsregistrering och verkliga SDK.

## Granska beteende med flera tur- och returresor

Det manuella MRTR-testet granskar det mellanliggande `InputRequiredResult`, bekräftar
metodens/schemats form och gör ett nytt försök med `ElicitResult`. Det provar också ett
obehörigt svar från lagringen och resultatet av att avböja/eller avbryta. JSON-RPC-testet
observerar samma flöde via en verklig stdio-pipe.

Testklienten använder aktuellt läge och skickar uttryckligen `server/discover`,
validerar och använder svaret samt kontrollerar den valda protokollversionen.
Ett regressionstest kör exempelklientens startpunkt via verklig SDK-routning
och kräver en upptäcktsbegäran trots den syntetiska upptäcktscachen i fast läge.
Det initierar inte en äldre session och härleder inte protokollstöd enbart från en
paketversion.
`input_required` är ett mellanliggande resultat, inte en lyckad och slutförd rapport.

## Verifiera PostgreSQL separat i en verklig miljö

Skapa och fyll en dedikerad databas enligt beskrivningen i
[labb 04](../04-Database/README.md). Ange `TEST_DATABASE_URL` som den begränsade
inloggningen för körning och kör sedan:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testet skapar eller tar aldrig bort en databas. Det godtar inte superanvändar- eller
`BYPASSRLS` autentiseringsuppgifter som giltiga belägg. Det använder en anslutningspool med en anslutning för att
testa återanvändning av kontext, verifierar kända totalsummor för Seattle och/Redmond, kontrollerar nekad åtkomst utan kontext, tvingar fram återställning
och försöker utföra en förbjuden skrivning.

Utan den DSN:en hoppar pytest över den aktiva kontrollen. Resten av testsviten
fastställer inte att PostgreSQL tillämpade RLS. Använd en tillfällig, förifylld databas, inte
produktionsautentiseringsuppgifter.

## Felsök vid varje gräns

Börja med `test_protocol.py` för affärsbeteende och använd sedan `test_stdio.py` för
serialisering/och inramning. Kontrollera vid aktiva fel databasanslutningen med den
begränsade inloggningen innan du startar en MCP-värd. Verifiera providerkonfigurationen
separat med godkända verktyg och sanerade loggar.

Använd brytpunkter i `operation`, lagringstransaktionen och provideradaptern. Logga verktygsnamn, resultat och varaktighet, inte indatavärden eller åtkomsttoken.
Logga verktygsnamn, resultat och varaktighet, inte indatavärden eller åtkomsttoken.
Låt stderr vara synligt för operatören; lägg aldrig till diagnostiska `print` anrop till
stdio-serverns stdout.

Servern loggar via Pythons `logging` modul till stderr. MCP-protokollbaserad
loggning är inaktuell från och med 2026-07-28, så exemplet anropar inte SDK:ns
hjälpfunktion för loggaviseringar. Trådtestet kontrollerar att en begäran som skickar med
metadata-nyckeln ändå inte får någon `io.modelcontextprotocol/logLevel` avisering, att operatörens loggrad visas på stderr och
`notifications/message`att stdout förblir ren JSON-RPC. Det anropar inte den borttagna beständiga
metoden för loggnivå. Kör testsviten med varningar som fel för att bevisa att appen inte använder
någon inaktuell SDK-hjälpfunktion:
inaktuell SDK-hjälpfunktion:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Utforma meningsfulla belastningstester

Latens är tiden det tar för en begäran. p95-latensen är värdet vid eller under
vilket 95 % av de observerade begärandelatenserna ligger. Ett jobb för kontinuerlig integration (CI)
kör automatiskt kontroller vid ändringar.

Använd syntetiska data och separata belastningsidentiteter. Öka samtidigheten stegvis,
med en fast korpus för frågornas/relevans. Mät p50-/p95-/och p99-latens, tidsgräns-
frekvens, väntetid i anslutningspoolen, databasens processoranvändning/I/O, providerns begränsning av anropsfrekvens och korrekthet mellan lagringar. Ta med
avbrott, providerfel 429/och 5xx, kalla cachar och en långsam
fråga medan en annan lagring är aktiv.

Ange datamängdens storlek, anslutningspoolens gränser, indexkonfiguration och maskinvarans/servicenivå,
begärandemix och uppmätta varaktighet. En snabb, mockad verktygsslinga är ett routing-
mikrobenchmark, inte ett resultat för genomströmning i produktion eller isolering mellan klienter.

## CI-kontrakt

CI bör använda CPython 3.13.17, installera `solution/requirements-test.txt`och köra
`python -m pytest -q` från `solution`. Låt jobbet misslyckas vid en utgångskod som inte är noll.
Inga aktiva autentiseringsuppgifter behövs för standardkontrollerna. Begränsa integrationsautentiseringsuppgifter
till ett skyddat jobb som körs vid behov; exponera dem inte för ej betrodd kod.

Containerbyggen, molndistribution och UI-interaktion är separata kontroller
och inte antaganden som följer av ett godkänt enhetstest.

## Testa

genom att införa en felaktig lagring i en testbegäran och ett felaktigt provider-
svar i mocktransporten. Kontrollera att vart och ett misslyckas vid den förväntade gränsen.
Ta sedan bort ändringarna och kör testerna igen. Skriv ned vilka belägg som skulle behövas
för att kontrollera varje externt beroende i en verklig miljö.

Kontrollera din förståelse: att `test_database.py` visar det mockade
transaktionskontraktet, inte att RLS faktiskt tillämpas. Det konfigurerade testet mot en aktiv databas
behövs för att kontrollera själva policyn.

## Det här har du lärt dig

Tester fastställer endast egenskaper vid de gränser som de faktiskt körs mot.
[Föregående: semantisk sökning](../07-Semantic-Search/README.md) |
[Nästa: VS Code-integrering](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->