# Paginering och stora resultatuppsättningar

Den här lektionen riktar sig till [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Beräknad tid:** 45–90 minuter, exklusive installation
och nedladdningar. Använd CPython `3.13.17` och den officiella `mcp` SDK:n `2.3.0`.

Innan du börjar, slutför [praktisk implementering](../README.md) eller var
bekväm med att köra en Python-klient och server via standardindata/standardutdata
(`stdio`). En markör är ett bokmärke från servern för nästa sida; en
ogenomskinlig markör är ett värde som klienten behandlar som otydligt.

Lär dig att returnera begränsade sidor, föra vidare en ogenomskinlig markör, bevara stabil sortering
och avvisa ogiltiga markörer. Den körbara
[servern](../../../../04-PracticalImplementation/pagination/server.py) och [klienten](../../../../04-PracticalImplementation/pagination/client.py) använder den officiella SDK:n.

## Varför paginera?

Om du returnerar en hel databas eller katalog kan minnet ta slut, den första
användbara responsen fördröjas och klientens kontext- eller begärandebudget överskridas. Hämta och
bearbeta en begränsad sida i taget.

MCP stöder markörpaginering för `tools/list`, `resources/list`,
`prompts/list`och `resources/templates/list`. En sida innehåller poster och,
när det finns ytterligare en sida, `nextCursor`. Klienten skickar exakt det värdet som
`cursor` i nästa begäran. En utelämnad eller null `nextCursor` avslutar genomgången.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Kör det fullständiga exemplet

Kör Python från den här katalogen `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klienten startar en egen underprocess och skriver ut alla tolv objektnamn i JSON.
Testsviten omfattar den här katalogen, en testfixtur med tom markör, cachelabbet
och det praktiska Python-exemplet.
Leta efter `"items": ["Item 001", ... "Item 012"]` och
`"supported_versions"` som innehåller `2026-07-28`. Den exakta JSON-koden skrivs ut på
en rad. Tryck på Ctrl+C om du vill avbryta i förtid.

Om PowerShell blockerar aktiveringen kan du använda tolken direkt i stället:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
därefter `.\.venv\Scripts\python.exe client.py` och
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` efter
installationen. Kontrollera att installationskommandot lyckades
i den aktiva miljön om en import misslyckas.

**Felsökning i Windows:** Upptäckt kan ta för lång tid även med
`PYTHONUNBUFFERED=1`. Om klienten eller testerna får timeout medan de väntar på
`server/discover`, kontrollera dina Python- och `mcp` versioner, dokumentera felet
och anta inte att katalogen har gåtts igenom.

Katalogen är offentlig, oföränderlig och avsiktligt liten: tolv resurser
som visas i sidor om fyra. Den demonstrerar inte databash prestanda eller
auktorisering. Båda ändpunkterna är lokala stdio-processer, inte fjärrtjänster.

## Förstå implementationen

### Serveråteranrop

[server.py](../../../../04-PracticalImplementation/pagination/server.py) använder SDK:ns lågnivå- `on_list_resources` återanrop
eftersom det behöver styra sidindelningen uttryckligen. Ett återanrop är en funktion som
SDK:n anropar när en begäran kommer in. Återanropet tar emot sidindelnings-
parametrar och returnerar ett `ListResourcesResult`. SDK:n lägger till serverns
detaljer och cachetips: private betyder att resultatet inte är avsett för en delad cache,
och noll giltighetstid betyder att det inte ska återanvändas som ett färskt resultat.

Servern känner bara igen de exakta bokmärken den kan utfärda för katalogens
version `v1`. Den omvandlar aldrig godtyckliga indata till en okontrollerad listförskjutning.
En tom, felaktigt formaterad, utanför intervallet eller inaktuell markör returnerar `-32602`
(`Invalid Params`), i stället för att tyst börja om från första sidan. Den här
servern utfärdar aldrig `""`, så här är en tom markör helt enkelt en som den inte
har utfärdat. En annan server kan utfärda `""` som en riktig markör; se
[Skilj en tom markör från en utelämnad](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` löser endast URI:er som finns i samma katalog; en okänd
post returnerar också `-32602`.

Strängrepresentationen av dessa bokmärken är inte ett klient-API. Klienter
får inte tolka den, öka den eller skapa egna bokmärken.

### Klientens genomgång

[client.py](../../../../04-PracticalImplementation/pagination/client.py) väljer det aktuella protokollet och skickar
`server/discover` för att fråga vilka funktioner servern stöder. SDK:n innehåller också ett
förifyllt upptäcktsresultat när en version väljs. Det lokala resultatet
bevisar inte i sig att servern tog emot en begäran, så klienten kontrollerar och
använder det faktiska svaret.

Genomgången gör sedan följande:

1. Begär den första sidan utan en markör.
2. Bearbetar de returnerade posterna och läser deras resurser.
3. Skickar vidare `next_cursor` oförändrad.
4. Avslutar endast när det inte finns någon nästa markör. Kontrollvillkoret är `cursor is None`, så
   en markör som är en tom sträng fortsätter genomgången.
5. Avvisar en upprepad markör i stället för att loopa för evigt.

Hjälpfunktionen `iter_pages(client)` i [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementerar steg 1,
3, 4 och 5 och ger en sida i taget.

Den här lilla demonstrationen samlar namnen på tolv objekt för att göra utdata lättlästa.
För stora datamängder bör du bearbeta eller ge tillbaka varje sida inuti loopen i stället för att
behålla alla poster. Begränsa också det totala antalet sidor, förfluten tid och efterföljande
resursläsningar efter programmets budget.

## Skilj en tom markör från en utelämnad

En begäran utan `cursor` ber om den första sidan. En begäran med
`cursor: ""` ber om den sida som servern angav med den tomma strängen.
Det här är olika begäranden och ska behandlas olika.

I [specifikationen för sidindelning](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
står det:

- Klienter **MÅSTE** behandla markörer som ogenomskinliga token.
- En tom sträng är en giltig markör och får därför **INTE** behandlas som
  slutet på resultaten.
- Klienter **BÖR** behandla en saknad `nextCursor` som slutet på resultaten.
- Ogiltiga markörer **BÖR** leda till ett fel med koden `-32602`.
- Klienter **FÅR INTE** anta en fast sidstorlek.

I [cachespecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
står det dessutom att servrar **MÅSTE** tillämpa samma `cacheScope` på alla sidor i svaret
för en given listbegäran.

Övning: jämför markören i Python med `None`. `if not cursor` och
`if cursor:` båda behandlar `""` som ”inga fler sidor”, vilket gör att genomgången avbryts i förtid
och tyst tappar resten av listan. I TypeScript ska du jämföra med
`undefined` i stället för att testa sanningsvärdet.

De [sidindelningstesterna](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) använder en liten
testserver vars första `nextCursor` är `""`. De kontrollerar varje fall
separat:

| Test | Begäran | Vad det visar |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Ingen markör | Servern returnerar den första sidan, och dess `nextCursor` är `""`, vilket betyder att fler resultat följer. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Servern returnerar den andra sidan, inte den första. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Genomgången skickar ingen markör, sedan `""`, därefter `page-3`, returnerar alla fem poster och varje sida har samma `ttlMs` och `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Första sidan från cachen, sedan `cursor: ""` | SDK-klienten cachade endast sidan utan markör. Begäran med `""` nådde fortfarande servern. |

Om du vill kontrollera testerna själv ändrar du `if cursor is None` i `iter_pages` till
`if not cursor` och kör dem. Genomgångstestet misslyckas eftersom bara den första
sidan hämtas. Återställ ändringen efteråt.

## Välj en markörstrategi

| Data | Lämplig metod | Viktig begränsning |
| --- | --- | --- |
| Oföränderlig katalog | Exakta versionsbaserade bokmärken | Avvisa inaktuella versioner |
| Tabell som ändras | Stabil nyckel plus skiljevärde | Definiera beteendet vid infogning/och borttagning |
| Ögonblicksrapport, låst till en viss tidpunkt | Ögonblicks-ID och sista nyckel | Låt sparade ögonblicksbilder löpa ut |
| Privat fråga | Tillstånd skyddat och knutet till anroparen | Auktorisera på nytt för varje sida |

När rader delar ett sorteringsvärde är ett skiljevärde ett ytterligare unikt värde,
till exempel ett objekt-ID, som ger dem en konsekvent ordning.

Ogenomskinligt betyder inte krypterat eller omöjligt att gissa. En markör är inte autentisering
eller tillstånd att läsa ett objekt. Base64 representerar data som text och är lätt att
avkoda; det är inte kryptering. Base64 ger inte i sig vare sig integritet eller
sekretess. För känsliga data ska markörtillstånd knytas till den verifierade
anroparen, frågan, sorteringsordningen, datamängdsversionen och utgångstiden. Avvisa manipulerat eller
utgånget tillstånd och undvik att lägga hemligheter i markörer.

För databaser ska sortering, filtrering och sidbegränsningar tillämpas i datakällan.
Att läsa in alla rader och sedan ta ut ett intervall löser inte minnesbelastningen.
Anta inte att katalogens itereringsordning är stabil mellan sidbegäranden.

## Validera beteendet

De [protokolltester](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) använder faktiska SDK-
klienter och underprocesser. De verifierar att:

- Alla tre sidor har begränsad storlek, är sorterade och fullständiga och överlappar inte.
- Den sista sidan saknar en fortsättningsmarkör.
- En upprepad begäran om den första sidan ger ett deterministiskt resultat.
- Ogiltiga och inaktuella markörer misslyckas i stället för att returnera en sida som ser ut som ett lyckat resultat.
- Listade resurser kan läsas; okända resurser misslyckas.
- Aktuella resultattyper och cachefält finns med.

De [sidindelningstesterna](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollerar
utelämnade markörer och markörer som är tomma strängar var för sig, enligt beskrivningen i
[Skilj en tom markör från en utelämnad](#tell-an-empty-cursor-from-an-omitted-one).
Kör båda filerna från den här katalogen:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Med [installationen av Inspector CLI](../README.md#inspector-cli-setup), kör:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspektors listkommando kan automatiskt följa markörer och visa alla
tolv poster. Använd SDK-testerna för att granska sidorna med fyra poster var för sig.

## Fortsätt lära dig

**Fundera över:** Varför måste en klient skicka tillbaka `nextCursor` oförändrad? Servern
bestämmer vad bokmärket betyder; att skapa eller ändra det kan välja
fel sida eller leda till ett fel om ogiltig markör.

Du har gått igenom tre begränsade sidor och lärt dig att en markör inte är en
auktoriseringsfullmakt. Gå tillbaka till [praktisk implementering](../README.md), eller
fortsätt till [bästa praxis](../../08-BestPractices/README.md) och
[fallstudier](../../09-CaseStudy/README.md). Mer om kontexthantering finns i
den valfria lektionen om [kontextteknik](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->