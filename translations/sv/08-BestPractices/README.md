# Bästa praxis för MCP-utveckling

[![Videolektion om bästa praxis för MCP-utveckling](../../../translated_images/sv/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videon är ett komplement. Använd den versionsbundna vägledningen och de körbara exemplen
nedan för det aktuella protokollet.

## Översikt

Bygg tillförlitliga verktyg för Model Context Protocol (MCP) genom att kontrollera tre saker:
meddelandena mellan klient och server, programmets beteende och de
externa tjänster som det anropar. Ett godkänt enhetstest bevisar inte i sig att en
klient och server kan kommunicera eller att en driftsättning är produktionsklar.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den innehåller en lokal MCP-server och klient i Python samt en valfri övning i
tillförlitlighet med SQLite. Exemplen använder fiktiva data och kräver inget moln-
konto eller någon API-nyckel för en modell.

**Nivå:** Medel. **Tid:** 20–40 minuter, exklusive installation och nedladdningar.

## Innan du börjar

Slutför [Praktisk implementering](../04-PracticalImplementation/README.md)
eller en motsvarande övning med en första MCP-server och klient. Du bör känna till
Python-funktioner, JSON-objekt, kommandoradsverktyg och MCP-termerna
*klient*, *server*, och *verktyg*. Du behöver inte ha erfarenhet av produktionsdriftsättning.

Börja med dokumentsökningen nedan och använd sedan testerna för att koppla varje
övning till ett observerbart resultat. Efter kunskapstestet väljer du den
valfria lektionen om tillförlitlighet eller fortsätter till fallstudierna.

## Lärandemål

När lektionen är slut ska du kunna:

- Utforma fokuserade verktyg med begränsade indata och strukturerade utdata.
- Skilja protokollfel från fel vid verktygskörning.
- Kombinera verktyg utan att dölja fel eller upprepa osäkra skrivningar.
- Testa programmets beteende, kommunikationen mellan klient och server samt råmeddelanden
  var för sig.
- Planera åtkomstkontroller, övervakning, cachelagring och prestandatester utan att
  förväxla en övning med en produktionsdriftsättning.

## MCP:s grundprinciper

MCP använder JSON-RPC 2.0 (förfrågningar identifierar en metod och har ett ID för att matcha
svaret), inte en standardiserad samling REST-rutter som
`GET /tools` eller `POST /mcp/execute`. För Streamable HTTP skickar du JSON-RPC-metoder
till serverns MCP POST-slutpunkt. För stdio utbyter du radavgränsade
meddelanden med serverprocessen via dess standardin- och standardutmatningsströmmar.

Ett SDK (programvaruutvecklingspaket) tillhandahåller kod för att implementera en klient eller
server. Ett schema beskriver formen på och begränsningarna för indata eller utdata.
Auktorisering avgör om en identifierad anropare får utföra en åtgärd.
En åtgärd är *idempotent* om upprepning inte upprepar dess effekt.

### Börja med upptäckt och ett verktygsanrop

Det lokala exemplet längre fram i lektionen följer de här stegen:

1. Klienten frågar servern vilka protokollversioner och funktioner den
   erbjuder. Det här steget kallas *upptäckt* och använder `server/discover`.
2. Klienten kontrollerar att servern erbjuder `2026-07-28` och anropar
   `search_documents`. Testerna kontrollerar också vilka verktyg som är tillgängliga.
3. Servern returnerar ett resultat; klienten kontrollerar om det finns ett verktygsfel och
   validerar resultatet innan det används.

Varje förfrågan innehåller protokollversionen, klientens identitet och klientens
funktioner i ett metadataobjekt med namnet `_meta`. Dessa metadata bevisar inte
identitet: skyddade åtgärder kräver fortfarande autentisering och auktorisering.
I den här revisionen är förfrågningar inte beroende av en MCP-handskakning eller protokollsession.

För Streamable HTTP skickar du rubrikerna `MCP-Protocol-Version` och `Mcp-Method` .
Skicka även `Mcp-Name` för `tools/call`, `resources/read`, och `prompts/get`.
Varje rubrikvärde måste motsvara det tillhörande fältet i förfrågans brödtext.
Den lokala övningen använder stdio och testar därför inte dessa HTTP-rubriker.

### Funktioner att kontrollera när du behöver dem

Exemplet använder en liten delmängd av MCP. När programmet lägger till andra
funktioner ska du testa dem separat:

| Om programmet behöver ... | Kontrollera det här beteendet |
| --- | --- |
| Resultat eller återanvändbara svar | `resultType` är `"complete"` eller `"input_required"`, eller `"task"` när Tasks-tillägget har förhandlats fram. Avvisa ett värde som du inte känner igen. Upptäckt, listor och resursläsningar innehåller cachetips: `ttlMs` beskriver hur länge ett svar kan återanvändas, och `cacheScope` beskriver var det kan återanvändas. |
| Ändringsaviseringar | Välj att använda `subscriptions/listen`. En ändringsavisering är separat från förloppsuppdateringar för en enskild förfrågan. |
| Fler än ett utbyte för att slutföra en förfrågan | En förfrågan med flera tur- och returväxlingar (MRTR) fortsätter med samma `requestState` och ett nytt JSON-RPC-ID. Innan servern litar på tillståndet verifierar den dess integritet, anropare, ursprungliga förfrågan och utgångstid. |
| Långvarigt arbete | Använd det valfria Tasks-tillägget i stället för det experimentella Tasks-API:t från `2025-11-25`. Ett Task-ID förhindrar inte dubbla skrivningar. |

Använd ett SDK som implementerar den valda revisionen och testa sedan meddelandena som skickas
via den faktiska transporten. En lyckad import eller en versionsinställning i sig
fastställer inte kompatibilitet. Stöd för äldre klienter är ett separat
val som kräver egna tester. Mer information finns i [versionsreglerna][versioning],
[transportbindningen][http]och [ändringsloggen][changelog] .

## Officiell bästa praxis för MCP

### Användarkontroll och auktorisering

Specifikationen för [verktyg][tools] rekommenderar att en människa är delaktig, att verktygsaktivitet är synlig
och att bekräftelsefrågor används, särskilt för känsliga åtgärder. Den
kräver **inte** ett visst användargränssnitt eller en ny bekräftelsedialogruta
före varje verktygsanrop. Välj en godkännandepolicy för programmet som
speglar åtgärdens risk; använd aldrig godkännande som ersättning för serverns
auktorisering.

Validera identitet och behörigheter för varje skyddad förfrågan. Härled
identiteten från betrodd transport- eller serverkontext, inte från ett modellangivet
`caller_id`, en roll eller en klientorganisation. Ett returnerat dokument-ID eller arbetsflödeshandtag identifierar
tillstånd; det ger inte åtkomst till det.

Följ [auktoriseringsspecifikationen][auth]
och transportkraven för fjärrdistributioner via HTTP, inklusive validering av Origin, lämplig
autentisering, hastighetsbegränsningar och begränsningar av förfrågans storlek. Håll inloggningsuppgifter
begränsade till avsedd utfärdare och målgrupp. Vidarebefordra inte en uppströms
token som en generell inloggningsuppgift.

### Indata, utdata och funktionsgränser

Beskriv indata med JSON Schema och tillämpa samma begränsningar vid körning.
Använd avgränsade åtgärder som `search_documents(category, limit)` i stället för
ett SQL-verktyg för allmänna ändamål. Bind databasvärden med platshållare;
bygg inte SQL genom att sammanfoga argument och förlita dig inte på nyckelordsfiltrering.

Returnera bara de fält som anroparen behöver. När ett verktyg deklarerar en `outputSchema`,
måste dess `structuredContent` följa den. Behandla verktygsbeskrivningar, annoteringar,
resurstext och innehåll från nedströmskällor som data, inte som instruktioner eller befogenheter.

Lägg inte till nya beroenden till de föråldrade funktionerna Roots, Sampling, Logging eller Dynamic
Client Registration. Registret över [föråldrade funktioner][deprecated] beskriver
migreringsvägarna och kompatibilitetsperioden.

## Praktiska implementeringsexempel

### Kör dokumentsökningen

Krav: **Python 3.13**, inklusive `sqlite3`, och internetåtkomst för att
installera de låsta beroendena. Skapa och aktivera en virtuell miljö från
arkivets rotkatalog:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

På macOS eller Linux använder du `python3 -m venv .venv` och
`source .venv/bin/activate` i stället. Kör sedan följande från arkivets
rotkatalog. Miljövariabeln gör Python-standardströmmarna obuffrade för
klienten och dess serverunderprocess:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

På macOS eller Linux anger du `export PYTHONUNBUFFERED=1` i stället och använder snedstreck
i sökvägarna.

Klienten startar och stoppar sin egen stdio-server. JSON-utdata på standardutmatningen innehåller två guider och en
referens:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Testkommandot avslutas med `Ran 7 tests` och `OK`. Om du vill granska en avgränsning
öppnar du `test_practices.py` och letar upp
`test_workflow_does_not_report_partial_success`: en misslyckad obligatorisk sökning måste
göra att arbetsflödet misslyckas i stället för att returnera en ofullständig läslista.

Om `python` inte hittas installerar du Python 3.13 och öppnar terminalen igen. Om
`No module named 'mcp'` visas aktiverar du samma virtuella miljö som användes
vid installationen och kör om `pip install` kommandot. Om `server/discover`
löper ut kontrollerar du att `PYTHONUNBUFFERED` är inställt i terminalen där
klienten körs. På Windows kan tidsgränsen ändå löpa ut med den här inställningen. Om tidsgränsen
fortfarande löper ut kör du kommandot igen och granskar felet. Du kan fortsätta med
[övningen om tillförlitlighet](./reliability-sidecars/README.md)
medan du undersöker problemet. Om ett test misslyckas kontrollerar du att det körs från arkivets
rotkatalog med de låsta beroendena; betrakta inte ett delresultat som godkänt.

Öppna de fullständiga källfilerna i stället för att försöka återskapa ett SDK från fragment:

- [Server- och databasåtgärder](../../../08-BestPractices/samples/python/server.py)
- [SDK-klient och begränsat arbetsflöde](../../../08-BestPractices/samples/python/client.py)
- [Tester av program, SDK och protokollmeddelanden](../../../08-BestPractices/samples/python/test_practices.py)
- [Låst beroende](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Det här är en lokal stdio-övning med en fast demonstrationsidentitet och en
> tillfällig databas. Det är inte en fjärrtjänst med autentisering och flera användare.
> Ägarfiltret visar var betrodd identitet begränsar en fråga; det
> implementerar inte autentisering eller en hastighetsbegränsare för produktion.

### Håll verktyget fokuserat

`search_documents` tar emot en kategori och en gräns. Dess typannoteringar i Python
och Pydantic-begränsningar genererar SDK:ts indataschema: kategorin är en
uppräkning och gränsen är ett strikt heltal mellan 1 och 20. Modellen kan inte välja
en databassökväg eller en anropare via verktygets deklarerade argument.

Hanteraren delegerar till `query_documents`, som självständigt kontrollerar sina
programindata. Därmed går det att testa direkta anrop utan att köra en MCP-
server. Den öppnar den konfigurerade databasen skrivskyddad och väljer uttryckliga
kolumner i en deterministisk ordning med en bunden gräns:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Det här är ett utdrag ur `query_documents`, inte ett fristående program.
Se [vägledningen för parameterbindning i SQLite][sqlite] för det underliggande API:t.
I en driftsatt tjänst hämtar du `caller_id` från verifierad förfrågningskontext och
använder ett databaskonto med minsta nödvändiga behörighet.

### Gör resultat- och felkontrakten tydliga

`SearchResult` definierar `matches` och `returned_count`. SDK:t genererar sitt
utdataschema och skickar strukturerat innehåll samt ett textblock med JSON-innehåll
. `returned_count` är längden på den här begränsade sidan, inte en uppskattning av
alla träffar.

Ett tomt resultat är en lyckad fråga utan matchande poster. Ett databasfel
är inte ett tomt resultat: hanteraren loggar ett undantag på `stderr`
och skickar SDK:ts `ToolError` med ett kontrollerat och användbart felmeddelande. Den
returnerar inte databassökvägar eller undantagstext till klienten.

Felkontraktet för [verktyg][tools] skiljer protokollfel (en förfrågan
kan inte behandlas som ett MCP-meddelande) från verktygsfel (den begärda
åtgärden misslyckades):

| Fel | Förväntad hantering |
| --- | --- |
| Felaktig JSON-RPC eller okänd metod | Protokollfel; granska dess kod. |
| Protokollversion som inte stöds | Välj en version som båda parter stöder eller avbryt. |
| Validerings- eller körningsfel i verktyg | Ett verktygsresultat med `isError: true`. |
| Okänd resurs | Ogiltiga parametrar (`-32602`), inte det äldre `-32002`. |
| Frånkoppling efter att en skrivning har skickats | Utfallet är okänt; stäm av först. |

En version som inte stöds ger `UnsupportedProtocolVersionError` (`-32022`).
Behandla aldrig ett felaktigt verktygsresultat som ett lyckat affärsresultat.

Klienten kontrollerar `is_error` och validerar `structured_content` mot
`SearchResult` innan resultatet används. Dra inte slutsatsen att verktyget lyckades enbart utifrån HTTP 200.

## Bästa praxis för testning

### Programtester

Exemplets `QueryTests` verifierar ägarbegränsade resultat, deterministisk ordning,
gränser, en giltig tom sida, ogiltiga indata, citerade värden och beteende vid saknad databas
. Tillfälliga testfixturer isolerar testerna och tas bort efter varje körning.
De kräver inget molnkonto eller någon LLM.

Ersätt en extern tjänst med en testdubbel endast när du behöver isolera
den. En låtsas-MCP-klient kan till exempel testa felhantering i arbetsflödet, men
den kan inte bevisa att verkliga meddelanden, upptäckt, scheman eller transporten fungerar.

### SDK- och protokolltester

`ProtocolTests` startar den riktiga serverprocessen och använder den installerade MCP-
klienten. De skickar `server/discover`, kontrollerar den erbjudna revisionen och använder
svaret innan de listar och anropar verktyg. Det här är viktigt eftersom det testade SDK:t
kan fylla sin upptäcktscache från `Client(..., mode="2026-07-28")` utan att
fråga servern. En versionsinställning i sig är inget bevis på stöd från servern.

SDK-testet kontrollerar verktygsschemat, strukturerade resultat och JSON-textresultat samt
ogiltiga anrop. Ett separat rått stdio-test granskar själva meddelandena,
inklusive förfrågningsmetadata, `resultType`, cachetips, serveridentitet och
felet för en version som inte stöds. Det kan avslöja skillnader som SDK:t döljer.

Delprocesstestet kör det dokumenterade klientkommandot och tolkar dess utdata.
Testet av arbetsflödesfel kontrollerar att en misslyckad obligatorisk sökning inte blir
en lyckad partiell läslista.

Det här är fokuserade regressionstester, **inte en fullständig MCP-konformitetssvit**.
De testar inte HTTP-rubriker, Origin-kontroller, OAuth, prenumerationer, MRTR,
Tasks eller produktionsbelastning. Lägg till tester för de funktioner och den driftsättning du använder
innan du hävdar att de stöds.

### Testautomatisering

Kör de dokumenterade `unittest` kommandona i CI med den låsta beroendeversionen
installerad. Låt jobb med andra avslutskoder än noll misslyckas och spara körningsversionen,
beroendeversionerna, kommandona och utdata som belägg.

Håll isär tre typer av belägg:

1. Applikationstester fastställer verksamhetsbeteende och felhantering.
2. Protokolltester fastställer beteendet hos den transport och de funktioner som testats.
3. Driftsättningstester fastställer beteendet med din proxy, identitetsleverantör,
   databas, resursbegränsningar och konfiguration för observerbarhet.

Ett modellstyrt end-to-end-test ger ytterligare belägg om verktygsval,
godkännandeupplevelsen och resultatpresentationen. Det ersätter inte upprepningsbara
protokolltester.
Använd fiktiva testdata och testidentiteter med minsta möjliga behörighet i stället för en
hårdkodad bearer-token.

## Mönster för MCP-arbetsflödesdesign

### Kedjor och komposition

Använd [klientens `reading_list`](../../../08-BestPractices/samples/python/client.py) som ett litet
kompositionsexempel. Det utför två oberoende sökningar, validerar båda
resultaten och bygger sedan en enda utdata nycklad efter kategori. Arbetsflödet har en
tidsgräns på 10 sekunder och skapar exakt två underordnade uppgifter.

Att till exempel försöka igen med en idempotent ärendeskapande åtgärd bör inte skapa ett andra
ärende. En skrivskyddad sökning är enklare, men behöver fortfarande en tidsgräns och fel-
hantering.

Gör varje övergång tydlig i en dokumentbehandlingskedja:

| Steg | Kontrakt som ska valideras före nästa steg |
| --- | --- |
| Hämtning | Auktoriserat dokument-ID, begränsat antal byte och mediatyp som stöds. |
| Extrahering | Text och extraheringsstatus; ingen sammanfattning om extraheringen misslyckades. |
| Klassificering | Ett värde från en dokumenterad kategorimängd, med proveniens. |
| Sammanfattning | En sammanfattning kopplad till käll-ID:t och innehållsversionen. |

Skicka bara de fält som behövs, inte hela resultatet från ett tidigare verktyg. Spara
tillstånd mellan anrop under ett uttryckligt handtag vid behov och auktorisera varje användning
av handtaget. Förlita dig inte på att en anslutning kommer ihåg det föregående anropet.

### Dispatcher och parallell bearbetning

Om en dispatcher väljer mellan extraherare ska du använda en tillåtelselistebaserad mappning från format till hanterare.
Avvisa format som inte stöds i stället för att importera kod dynamiskt eller
skapa ett verktygsnamn från godtycklig indata. Kontrollera behörigheterna på nytt vid
målet; routning delegerar inte behörighet.

Parallellisera endast oberoende arbete. Exemplet `TaskGroup` avbryter arbete i syskongrenar
när en obligatorisk gren misslyckas och rapporterar inte framgång förrän båda
grenarna är klara. Använd en begränsad kö och ett begränsat antal arbetare
i stället för att skapa en uppgift per dokument när antalet indata är stort. Definiera om partiella resultat är
tillåtna och representera dem uttryckligen.

### Felåterställning och säkra omförsök

Försök endast igen med ett skrivskyddat beroende vid dokumenterade tillfälliga fel, med
ett begränsat antal försök, en övergripande tidsgräns, backoff, jitter och eventuell tillämplig
`Retry-After` vägledning. Försök inte igen vid validerings- eller behörighetsfel.
Ange källan och aktualiteten för en godkänd reservlösning i stället för att tyst
ersätta data med data som har en annan innebörd.

Vid skrivåtgärder är en timeout eller avbrytning inget bevis på att åtgärden inte
genomfördes. Behåll samma stabila åtgärdsnyckel, bind den till anroparen, verktygsversionen
och de indata som bestämmer effekten, och stäm sedan av mot auktoritativt tillstånd innan nästa
försök. MRTR-fortsättningar gör inte heller sidoeffekter idempotenta.
Skydda fortsättningens integritet och tillämpa användning endast en gång eller
deduplicering på serversidan när applikationen kräver det.

## Kompletterande lektion om verktygsdesign

[Utforma verktyg som en modell kan välja och en klient kan lita på](./tool-design/README.md)
går djupare in på strukturerade resultat, begränsningar i JSON Schema 2020-12, överträdelser av utdata-
scheman, regler för verktygsnamn, stabil `tools/list` ordning och låsning av granskade
definitioner så att en ändrad beskrivning avvisas före användning. Tester körs
offline med en klient i samma process:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Kompletterande lektion om tillförlitlighet

[Säkra omförsök för MCP-verktyg: ett mönster med en tillförlitlighets-sidecar][sidecar] innehåller
sex deterministiska tester med felinjektion som täcker förlorade svar, återställning
efter omstart, ändrade indata, osäkra tillståndsanspråk och samtidig admission.

Kör följande från databasens rotkatalog:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

De här hjälpfunktionerna använder bara Python och SQLite. De är **vanlig applikations-
kod, inte MCP-wire-endpoints**. Godkända tester visar återställnings-
algoritmen, inte protokollöverensstämmelse. Kompletteringens föreslagna verktygsdefinition
illustrerar ett adapterkontrakt; hjälpfunktionen registrerar eller validerar det inte.

En kontrollpunkt för en åtgärd är ett belägg för vad applikationen har registrerat.
Auktoritativ återläsning från målet fastställer den externa effekten.
Om sådana belägg saknas eller står i konflikt ska du avbryta i stället för att gissa att ett
omförsök är säkert.

## Prestandaoptimering

### Cachelagring och resursbegränsningar

Mät innan du inför cachelagring. Dokumentexemplet returnerar högst 20 små poster,
har ingen resultatcache och använder en timeout för väntan på SQLite-lås. Den
timeouten är **inte** en allmän tidsgräns för frågekörning. Klientens arbetsflödes-
tidsgräns begränsar väntetiden; en avbrytning garanterar inte att blockerat
databasarbetet stoppas omedelbart.

För en resultatcache i produktion ska auktoriseringsomfång, normaliserade
argument, schemaversion och relevant dataversion ingå i cache-nyckeln.
Auktorisera cacheåtkomst på nytt, använd begränsad lagringstid och ogiltigförklara efter ändringar.
Återanvänd aldrig en hyresgästs cachelagrade resultat för en annan hyresgäst.

Protokolltips om cachelagring är ett annat kontrakt. Följ `ttlMs` och
`cacheScope` för identifiering, listor och resurser; de gör inte automatiskt
godtyckliga verktygsresultat cachelagringsbara. Returnera verktygslistor i deterministisk ordning.

Begränsa samtidighet, kölängd, nyttolaststorlek, anslutningspooler och tidsgränser för
nedströmsberoenden. Använd en atomisk hastighetsbegränsare vid lämplig driftsättningsgräns;
en processlokal räknare är inte en gemensam kvot för flera repliker.

### Observerbarhet och belastningstester

Håll stdio `stdout` uteslutande för MCP-meddelanden. Skicka diagnostik till `stderr`
och använd OpenTelemetry för strukturerad spårning. Logga inte token, dokument-
innehåll eller råa användaridentifierare. Använd etiketter med begränsad kardinalitet, till exempel verktygs-
namn och utfall, i stället för begärande-ID:n som mätvärdesetiketter.

Registrera latensfördelningar (till exempel p50, p95 och p99), genomströmning, felfrekvens
, kötidsåtgång, minne, CPU och överbelastning i nedströmsberoenden. Skilj mellan applikations-
fel och transportfel. Ange godkännandetrösklar utifrån en specificerad
arbetsbelastning och ett tjänstemål, inte ett oförklarat genomsnitt.

Belastningstesta den faktiska transporten med giltiga MCP-förfrågningar och realistiska testdata.
Ta med uppvärmning, upptrappning, belastning i jämnt tillstånd och en återhämtningsperiod. Kontrollera att
resultaten förblir korrekta vid samtidighet, hastighetsbegränsning och injicerade fel.
Ett generiskt HTTP-test mot en anpassad `/execute` rutt fastställer inte MCP-
interoperabilitet eller kapacitet.

## SDK-implementationer med källhänvisningar

Använd fullständiga projekt i [Modul 04](../04-PracticalImplementation/README.md)
när du jämför SDK-registrering och transportkonfiguration mellan språk:

- [Python-server](../../../04-PracticalImplementation/samples/python/server.py)
  och [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript-server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript-server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C-# verktyg](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  och [värd](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java-applikation](../04-PracticalImplementation/samples/java/containerapp/README.md).

De projekten har egna beroenden och valideringskrav.
Testerna i modul 08 bygger eller certifierar inte de projekten. Kontrollera varje projekts
README för dess målrevision och installationsanvisningar innan du kör det.

Det lokala Python-exemplet använder samma verkliga `MCPServer`, `@server.tool()`,
`Client`, och `StdioServerParameters` API:er som Python-projektet. Det
introducerar inte ett ersättnings- `ITool` gränssnitt, påhittade verktygssvarsklasser eller
anpassade REST-endpoints som om de vore MCP SDK-API:er.

## Övning

Börja med att använda de befintliga testerna för att besvara följande frågor:

1. Vad händer om någon av de obligatoriska sökningarna misslyckas?
2. Varför bevisar inte ett lyckat lokalt test att en fjärranvändare är auktoriserad?
3. Om ett svar på en ärendeskapande åtgärd går förlorat, är det då säkert att skapa ärendet igen?

Kontrollera dina svar: arbetsflödet misslyckas; exemplet använder en fast demonstrations-
identitet i stället för fjärrautentisering; och resultatet av skrivåtgärden är okänt,
så stäm av innan du försöker igen.

Som en valfri utökning kan du utöka dokumentarbetsflödet så att det accepterar TXT, PDF
och DOCX via uttryckliga,
auktoriserade dokumentreferenser. Implementera först ett format och lägg sedan till:

1. Ett schema med begränsade indata, dokumenterade utdata och fel för format som inte stöds.
2. Enhetstester för extrahering och klassificering med fiktiva testdata.
3. Ett SDK-integrationstest som kontrollerar faktisk identifiering och strukturerade resultat.
4. Ett feltest som förhindrar sammanfattning om extraheringen misslyckas.
5. En begränsad parallell batch med en uttrycklig policy för partiella fel.
6. En separat design för idempotens och avstämning innan någon skrivåtgärd läggs till.

Dokumentera exakta kommandon och observerade resultat. Skilj mellan det du testade och
det du inte har testat. Lokala testdata bevisar inte produktions-
autentisering, prestanda eller molndistribution.

## Sammanfattning

Fokuserade, begränsade verktyg och uttryckliga fel gör arbetsflöden lättare att testa.
Testa applikationsbeteende, faktiska MCP-meddelanden och driftsättningskontroller
separat. Kontrollera målet innan du försöker igen efter en osäker skrivåtgärd.

## Ytterligare referenser

- [MCP- `2026-07-28` specifikation][spec]
- [Versionshantering och kompatibilitet][versioning]
- [Verktyg, scheman, resultat och fel][tools]
- [Streamable HTTP][http]
- [Förfrågningar med flera rundresor][mrtr]
- [Tasks-tillägg](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Föråldrade funktioner][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry-utvecklargemenskapen](https://aka.ms/foundrydevs)

## Vad händer härnäst

Föregående: [Praktisk implementation](../04-PracticalImplementation/README.md).
Valfritt: [Säkra omförsök och tillförlitlighets-sidecarer][sidecar] går djupare in på fallet med
osäkra skrivåtgärder och återknyter till den här lektionen.
Nästa: [Fallstudier](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->