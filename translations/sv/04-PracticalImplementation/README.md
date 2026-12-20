# Praktisk implementering

[![Bygg, testa och distribuera MCP-applikationer](../../../translated_images/sv/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Använd den versionshanterade källkoden nedan när videon visar äldre SDK-syntax.

Det här kapitlet omsätter MCP-koncept i fungerande verktyg, resurser, prompter och
klienter. Börja med ett lokalt exempel, testa dess protokollbeteende och överväg sedan
de ytterligare kontroller som krävs för en fjärrdistribution.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Beräknad övningstid:** 60–120 minuter,
exklusive konfiguration, nedladdningar och etablering av molnresurser.

## Innan du börjar

Gå först igenom lektionerna om [testning](../03-GettingStarted/08-testing/README.md) och
[distribution](../03-GettingStarted/09-deployment/README.md) .
Du bör kunna köra en lokal server, använda en klient för att anropa ett verktyg och
förklara varför fjärråtkomst kräver autentisering och auktorisering. Välj
ett språk du kan läsa; du behöver inte installera alla körtidsmiljöer.

Ett **SDK** ((software development kit)) är en uppsättning bibliotek för att bygga
programvara. **stdio** (standard input/output) gör det möjligt för en klient att utbyta meddelanden
med en process som den startar. En **cache** lagrar ett resultat för eventuell återanvändning;
cachemetadata talar om för en klient om och hur länge det får återanvända resultatet. En
**gateway** ligger mellan en klient och en server och kan kontrollera eller dirigera nätverks-
förfrågningar.

## Lärandemål

När lektionen är slut kan du:

- Implementera MCP-funktioner med ett officiellt SDK.
- Felsöka och testa faktiska interaktioner mellan klient och server.
- Bygga återanvändbara verktyg, resurser och prompter.
- Utforma ett arbetsflöde som kombinerar flera verktyg.
- Förklara paginering, felhantering och gränser för fjärrdistribution.

## Övning: välj ett exempel

1. Välj en rad och följ anvisningarna för konfiguration och testning. Python är en
   bra startpunkt om du vill se en server och klient tillsammans.
2. Hitta ett registrerat verktyg och följ dess indata genom klientanropet
   och resultatet. Hitta sedan en resurs eller prompt, om exemplet innehåller en.
3. Kör ett test med ogiltig indata i exemplets tester. Ta reda på om
   felet är ett valideringsfel, ett verktygsfel eller ett anslutningsproblem.
4. Gå sedan tillbaka hit för övningen och kunskapskontrollen nedan.

Exemplens README-filer använder PowerShell-kommandon; kör dem från de angivna
katalogerna. Konfiguration och beroenden varierar mellan språken.

| Exempel | SDK-mål | Körtidsmiljö | Fokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP-server och lokal Aspire-orkestrering |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-integrering och leverantörsgränser |
| [JavaScript](samples/javascript/README.md) | Modulär server/klient `2.4.0` | Node.js `26.14.0` | Kompletteringsverktyg, resursmall, händelser |
| [TypeScript](samples/typescript/README.md) | Modulär server/klient `2.4.0` | Node.js `26.14.0` | Typad motsvarighet och delade protokolltester |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Verktyg, resurser, prompter, komplett klient |
| [Paginering](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Begränsade katalogsidor och validerade markörer |
| [Cachning](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` och `cacheScope` tips, cachelägen, delade lager |

Det här är valideringsmål, inte ett löfte om att alla externa värdar eller
tjänster stöder den här revisionen. SDK-versioner och protokollrevisioner har
olika versionsnummer. Följ anvisningarna och kontrollera underlaget för varje exempel.

Kompletteringsverktygen i Node och Python använder `demo-model` och simulerade svar.
De anropar inte en leverantör och styrker inte faktisk modellkvalitet, svarstid eller
tokenanvändning. Där det är tillämpligt injicerar testerna leverantörsgränser; direkta molnanrop
är separata kontroller.

Officiella referenser:

- [SDK-översikt](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuell specifikation](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementera serverns grundfunktioner

**Resurser** exponerar kontext via URI:er. Lista resurser eller resursmallar
och läs sedan en specifik URI. Python-exemplet exponerar `models://` och en
`greeting://{name}` mall. Resursåtkomst kräver fortfarande auktorisering när
informationen inte är offentlig.

**Prompter** tillhandahåller återanvändbara meddelanden som ett program kan presentera för en
modell. Python- `review_code` prompten infogar den angivna koden i en gransknings-
begäran; den kör inte koden och utför inte själva granskningen.

**Verktyg** exponerar anropbara åtgärder med indatascheman. En modell kan föreslå ett
anrop, men värden styr körning, användargodkännande och åtkomst. Validera
argument, auktorisera den begärda åtgärden och returnera ett synligt fel vid
misslyckande. Schemavalidering i sig auktoriserar inte en åtgärd.

Läs den länkade källkoden i stället för att kopiera äldre kod för `.tool(...)`, initiering,
eller återanropsfragment från server till klient. Node-exemplen använder modulär SDK-
registrering och den moderna `serveStdio` ingångspunkten. Python-klienten låser fast
revisionen och skickar uttryckligen en identifieringsbegäran, så att SDK:ts syntetiska
cache för låst identifiering undviks.

## Testa protokollbeteendet

Det moderna protokollet använder inte `initialize`,
`notifications/initialized`, eller `Mcp-Session-Id`. Varje begäran innehåller sin
version och klientmetadata. Servrar implementerar `server/discover`, returnerar
servermetadata och avvisar revisioner som inte stöds.

Testerna startar riktiga klienter och servrar. Vissa utbyter meddelanden mellan
processer via stdio; andra skickar HTTP-förfrågningar till en loopback-adress, som
stannar på din egen dator. Vissa tester granskar också de ursprungliga meddelandena,
inklusive resultattypen och cachemetadata, i stället för att bara granska Inspectors
formaterade visning.

Den delade Node-testsviten installerar båda språkvarianterna, bygger TypeScript
och körs en gång från JavaScript. Python-sviten startar även paginerings-
och cachningsprogrammen. Följ respektive README för exakta kommandon.

Håll loggar borta från stdout för stdio-servrar. Undersök ett fel innan du försöker igen;
om du försöker upprepa en skrivning utan en programåtgärdsnyckel och avstämning kan
dess sidoeffekt upprepas. En programåtgärdsnyckel är en identifierare som programmet
använder för att känna igen återförsök av samma skrivning; servern måste kontrollera och registrera
den för att skyddet ska fungera. Avstämning innebär att kontrollera om
skrivningen redan har fått effekt innan du bestämmer nästa steg. För större
listor kan du följa [pagineringövningen](pagination/README.md).

## Konfiguration av Inspector CLI

Inspector är ett valfritt verktyg för att skicka förfrågningar till en MCP-server; exempeltesterna
kräver det inte. Följ instruktionerna för [att bygga från källkod](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
för att bygga Inspector `2.18.0`och ange sedan CLI-sökvägen i PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Gå tillbaka till den valda exempelkatalogen och kör dess dokumenterade CLI-kommandon.
Ange alltid `--protocol-era modern`: ad hoc-kommandon använder annars
legacy som standard. `--connect-timeout 15000` tar millisekunder. Använd ett variadiskt
`--tool-arg` alternativ för flera `key=value` argument.

Det här bygger CLI:t, inte det interaktiva webbprogrammet. Använd endast
icke-känsliga exempeldata och granska beroendena innan du använder privata data.

## Säkra en fjärrdistribution

Lokala stdio-exempel bygger på att processer startas på ett betrott sätt. Att placera ett exempel bakom en
nätverkslyssnare innebär inte automatiskt att autentisering eller auktorisering läggs till.
För Streamable HTTP måste varje begäran innehålla matchande `Mcp-Method` och, där det
krävs, `Mcp-Name` headervärden. En gateway måste bevara meddelandekroppen och nödvändiga
metadata, validera eller vidarebefordra den lämpliga autentiseringsutmaningen och
inte återinföra det borttagna sessions-ID:t eller det äldre `/sse` flödet.

Azure API Management är ett exempel på en gateway. Den kan tillämpa policyer och
begränsa begärandefrekvensen, men servern måste fortfarande kontrollera att en token utfärdats
för den och att anroparen får utföra den begärda åtgärden. Vidarebefordra inte en
token som är avsedd för en annan resurs direkt till en nedströms tjänst.
Ta bort autentiseringsuppgifter och känsliga begärandekroppar från loggar.

Gör den här distributionsövningen när det lokala exemplet har klarat testerna:

1. Välj HTTP-exemplet och dokumentera dess faktiska port, slutpunkt och körtidsmiljö.
2. Paketera den aktuella källkoden, inte en äldre extern mall som antas vara
   kompatibel med protokollet. Förvara hemligheter i plattformens hemlighetslager.
3. Konfigurera HTTPS och auktorisering innan du öppnar för offentlig åtkomst. Kontrollera att
   tokenen är avsedd för den här servern och endast ger de behörigheter
   som anroparen behöver.
4. Konfigurera hanteringen av gatewayens begärande-/headrar och begränsade begärandestorlekar,
   körtider och frekvenser.
5. Verifiera identifiering och en tillåten åtgärd via gatewayen med en riktig SDK-klient.
   Verifiera även att saknade token, fel målgrupp och otillräckliga
   behörigheter samt motstridiga metod-/namn i headrar leder till fel.
6. Testa rensning, rotation av autentiseringsuppgifter och observerbarhet utan att logga
   token eller rått privat innehåll.

De lokala exemplen konfigurerar inte en fjärrdistribution, identitetsleverantör
eller gatewaypolicy. Verifiera var och en separat innan du exponerar en tjänst.
Det kan medföra kostnader att etablera resurser; använd en testprenumeration och rensa bort
resurserna.

Se [auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [säkerhetslektionerna](../02-Security/README.md) innan distribution.

## Övning

Utforma ett arbetsflöde för ett problem inom ditt område:

1. Identifiera tre eller fyra användbara åtgärder och vilka behörigheter de kräver.
2. Rita hur värden, modellleverantören, MCP-klienten och servern samverkar.
3. Implementera en åtgärd med det faktiska SDK-mönstret från ett körbart exempel.
4. Lägg till en prompt som beskriver hur den ska användas utan att ge ytterligare behörigheter.
5. Testa lyckad körning, ogiltig indata, nekad åtkomst och en upprepad begäran.
6. Avgör vilket tillstånd som behöver en uttrycklig referens, giltighetstid eller åtgärdsnyckel.

## Kontrollera dina kunskaper

1. Vad är skillnaden mellan ett verktyg, en resurs och en prompt?
2. Varför auktoriserar inte schemavalidering i sig ett verktygsanrop?
3. Vad måste en klient göra med en pagineringsmarkör?

**Svar:** Ett verktyg utför en åtgärd, en resurs tillhandahåller kontext och en
prompt tillhandahåller återanvändbara meddelanden. Auktorisering avgör separat om
anroparen får utföra åtgärden. Skicka tillbaka markören oförändrad tills
servern inte längre returnerar någon nästa markör.

## Sammanfattning och nästa steg

Du har följt en lokal MCP-åtgärd och funderat över vad som förändras vid en nätverks-
gräns. Fortsätt med [paginering](pagination/README.md) och
[cachning](caching/README.md) för fokuserade frivilliga övningar och tillämpa sedan det du
har lärt dig i
[bästa praxis](../08-BestPractices/README.md) och
[fallstudier](../09-CaseStudy/README.md). För en mer ingående frivillig inriktning, se
[avancerade ämnen](../05-AdvancedTopics/README.md).

**Föregående lektion:** [Distribuera MCP-servrar](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->