# Gemenskap och bidrag

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Beräknad tid:** 20–40 minuter, exklusive installation.
Den valfria [praktiska CSV-övningen](samples/python/README.md) tar uppskattningsvis
45–90 minuter, exklusive installation.

**Innan du börjar:** Slutför [avancerade ämnen i modul 05](../05-AdvancedTopics/README.md),
eller gå igenom lektionerna där efter behov. Du bör känna till hur en MCP-klient anropar ett verktyg på en
server och vara bekväm med att läsa Python-funktioner och JSON. För den
valfria övningen behöver du också en terminal och Python; exempel-README-filen
innehåller installationsanvisningar.

[![Så bidrar du till MCP: verktyg, dokumentation, kod med mera](../../../translated_images/sv/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Välj bilden för att se lektionen. Använd den versionshanterade källan nedan när
videon visar äldre SDK-syntax eller äldre bidragsrutiner.

## Översikt

Bidra till Model Context Protocol (MCP) genom dokumentation, felrapporter,
programutvecklingskit (SDK) -korrigeringar och servrar som underhålls oberoende. Den här lektionen kombinerar vägledning för gemenskapen med ett körbart verktyg för
kommaseparerade värden
CSV (CSV), ett textformat för tabelldata.

Ett SDK är ett bibliotek som hjälper dig att implementera protokollet. Exemplet använder
Python-SDK:t `mcp==2.3.0` och CPython `3.13.17`. Paketversionen och
protokollrevisionen är olika identifierare.

## Lärandemål

När lektionen är slut kan du:

- Hitta rätt MCP-gemenskap och kanal för bidrag.
- Skilja mellan ändringar i specifikationen och bidrag till SDK:er och servrar.
- Köra och utforska ett anpassat MCP-verktyg.
- Förbereda ett avgränsat bidrag med reproducerbara belägg.
- Förklara hur du delar en server utan att hitta på ett API för paket på protokollnivå.

## MCP:s ekosystem för gemenskapen

Protokollansvariga, SDK-ansvariga, serverutvecklare, integrationsleverantörer
och användare bidrar i olika kodförråd. Börja med projektets
bidragsguide i stället för att anta att samma process gäller överallt.
Ett **ärende** beskriver ett problem eller förslag; en **pull-förfrågan (PR)** föreslår
en specifik ändring som andra kan granska. En server tillhandahåller operationer som kallas
**verktyg**, och en klient begär dessa operationer för värdens räkning.

### Officiella kanaler och resurser

- [MCP:s GitHub-organisation](https://github.com/modelcontextprotocol)
- [MCP-dokumentation](https://modelcontextprotocol.io/)
- [MCP-specifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP:s kommunikationskanaler](https://modelcontextprotocol.io/community/communication)
- [Arbets- och intressegrupper](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referensservrar](https://github.com/modelcontextprotocol/servers)
- [Översikt över officiella SDK:er](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Resurser från gemenskapen

Kataloger som underhålls av gemenskapen, till exempel
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) och
[PulseMCP](https://www.pulsemcp.com/) hjälper dig att hitta projekt. De är inte
belägg för att en server är säker, underhålls eller är kompatibel med din värd.
Granska källkoden, versionshistoriken, begärda behörigheter och testresultat.
Använd den officiella kommunikationssidan för att hitta aktuella diskussionskanaler
i stället för att förlita dig på en obekräftad inbjudan eller tagg.

## Bidra till MCP

### Välj rätt sorts bidrag

Ett **schema** beskriver datastrukturen. Ett **regressionstest** fångar ett
tidigare observerat problem om det uppstår igen.

| Bidrag | Belägg att ta med |
| --- | --- |
| Specifikation eller schema | Problem, revision, gruppdiskussion, prototyp |
| Felrättning i SDK | Exakt version, reproduktion, misslyckat regressionstest |
| Dokumentation | Källunderbyggd korrigering, länkar, körbara exempel |
| Nytt verktyg eller ny server | Versioner, scheman, gränser, tester, installation |
| Stöd till gemenskapen | Reproduktionsdetaljer utan privata uppgifter |

Använd bidragsguiden för specifikationen vid protokolländringar, den berörda
SDK:ns ärendehanterare för SDK-fel och dokumentationskodförrådets guide
för dokumentationskorrigeringar. Nya servrar kan finnas i egna kodförråd.

Dokumentation, ärendehantering, testning, mentorskap och förbättringar av tillgänglighet
är också värdefulla bidrag. Följ varje kodförråds uppförandekod,
licens, bidragskrav och policy för att redovisa AI-hjälp.

### Processen för bidrag till specifikationen

Den [officiella bidragsguiden](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
kräver konkreta implementeringsbelägg och leder förslag genom processen för
[förslag till specifikationsförbättring (SEP) processen](https://modelcontextprotocol.io/community/sep-guidelines).
Diskutera ett förslag med den relevanta arbetsgruppen innan du skriver ett utkast och
skaffa en sponsor innan du markerar en SEP-pull-förfrågan som redo för granskning.

Vid det kontrollerade datumet kunde endast medlemmar i `modelcontextprotocol` GitHub
-organisationen skapa pull-förfrågningar till specifikationens kodförråd.
Icke-medlemmar bör använda dess ärendemallar eller arbetsgrupper för att få en ändring
beaktad. Den här begränsningen är ingen generell regel för SDK:er eller oberoende
serverkodförråd; läs deras egna guider.

### Konfigurera målrepositoriet

Följ de aktuella
[installationsanvisningarna](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Använd dess `.nvmrc` (Node-version) och låsfilens (beroendeversioner), inte
körningskraven för ett orelaterat SDK. Skriptnamnen nedan kontrollerades mot
[`package.json` den `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Uppgift | Uppströmsskript |
| --- | --- |
| Validera TypeScript-schemats källkod | `npm run check:schema:ts` |
| Generera schemaartefakter på nytt | `npm run generate:schema` |
| Kontrollera dokumentationen | `npm run check:docs` |
| Formatera källkod och dokumentation | `npm run format` |
| Förhandsvisa dokumentationen | `npm run serve:docs` |

Den lokala CSV-övningen kör inte dessa uppströmsskript. Vissa kräver ett
POSIX-kompatibelt skal, till exempel Bash; se uppströmsguiden för din
miljö. Redigera inte genererade schemaartefakter manuellt.

## Bidragsövning: en lokal CSV-server

Ett MCP-verktyg är en operation som en server tillhandahåller, inte en underklass från ett
protokolldefinierat ”standardbibliotek”. Det här exempel som tagits fram för kursen använder
det officiella Python-SDK:ts `MCPServer` och `@mcp.tool()` API:er.

Öppna det [körbara exemplet och installationsanvisningarna](samples/python/README.md).
Övningen är frivillig: du kan läsa bidragsvägledningen och fortsätta
till modul 07 utan att installera något. Den kommunicerar via standard
in- och utdata (stdio), en kanal mellan lokala processer.
De fullständiga källfilerna är:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): sammanfatta CSV, filtrera rader efter en
  bokstavlig delsträng eller konvertera rader till JSON-kompatibla poster.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): starta servern via stdio, skicka
  en upptäcktsbegäran, lista dess verktyg och prova varje operation.
- [Tester](../../../06-CommunityContributions/samples/python/test_csv_server.py): verifiera CSV-beteende, begränsade
  indata, synliga fel och faktiska protokollbegäranden.

Övningen accepterar endast CSV-text. Den hämtar inte URL:er, läser inte lokala filer,
läser inte in modeller och kräver inte pandas. Indata begränsas till 16 384 byte UTF-8,
(en teckenkodning), 100 datarader och 32 kolumner. Den avvisar
dubbla eller tomma rubriker och rader med inkonsekvent bredd. CSV-värden förblir
strängar: konverteringen härleder inte
numeriska typer, kör formler eller ändrar filer.

### Bidra med en felrättning

Anta att ett CSV-filter felaktigt behandlar användarens sökvärde som ett reguljärt
uttryck. En bokstavlig `.` skulle då matcha nästan varje rad i stället för en
punkt. Exemplet
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) visar det avsedda
beteendet genom ett verkligt verktygsanrop. Det här är en kursövning, inte ett påstående
om att ett officiellt SDK innehåller det felet.

För ett bidrag till ett befintligt projekt:

1. Reproducera det rapporterade beteendet med en exakt version.
2. Lägg till ett avgränsat regressionstest som misslyckas före rättningen.
3. Gör den minsta möjliga ändringen och kör projektets föreskrivna kontroller.
4. Beskriv orsaken, det förväntade beteendet och de observerade resultaten i din PR.

### Utöka verktyget

Välj en förbättring, till exempel att välja en delmängd av kolumner. Definiera
indata-/och utdatakontraktet, behåll de befintliga gränserna, avvisa okända kolumner
och lägg till ett verkligt klienttest innan du ändrar implementationen. Returnera inte
ett framgångsmeddelande för en operation som inte har implementerats.

Servern implementerar redan sammanfattning, filtrering och konvertering. En transformering
annonseras avsiktligt inte; att lägga till en sådan är en utökningsuppgift,
inte en ofärdig kodväg som döljs bakom ett framgångsrikt svar.

### Förstå det aktuella protokollbeteendet

MCP `2026-07-28` skickar version, identitet och funktioner med varje begäran;
det använder ingen initieringshandskakning eller MCP-sessionsidentifierare. Se
[versionshantering och kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Exempelk klienten begär `server/discover` för att fråga servern vilka protokollversioner
och funktioner den stöder. Den validerar svaret och väljer målrevisionen.
Den låsta Python-klienten kan annars använda ett lokalt skapat
upptäcktsresultat, så den uttryckliga begäran kontrollerar den faktiska servern. Därefter
listar den verktyget och gör verkliga stdio-anrop.

SDK:t genererar och validerar verktygets indataschema (en beskrivning av
godtagna argument) från funktionssignaturen med annoteringar. Programmets
validering tillämpar fortfarande gränserna för UTF-8-byte och rader.
Ogiltig CSV returnerar ett felresultat från verktyget, inte påhittade data eller ett lyckat
tomt svar. Tester kontrollerar också att en protokollrevision som inte stöds avvisas.

## Skapa och dela MCP-servrar

### Använd ett officiellt SDK

Översikten över [SDK:er](https://modelcontextprotocol.io/docs/sdk) länkar till språkimplementationer
och deras stödnivåer. För ett annat språk bör du utgå från
dess aktuella exempel och paketmanifest i stället för att översätta Python-klassnamn
till API:er som du gissar dig till.

Det här modulens körbara exempel är skrivet i Python. För ett annat språk följer du dess
SDK-bidragsguide och verifierar den valda versionen innan publicering.

### Dela kod och installationsanvisningar

Dela ett serverkodförråd med licens, låsta beroenden, körbar
källkod, tester och en README. Dokumentera dess transport, protokollrevisioner som stöds,
indata-/och utdatascheman, felhantering, behörigheter och resursgränser.
Skilj mellan en lokal stdio-process och en fjärrtjänst.

Om du distribuerar ett Python-paket följer du
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Använd dess aktuella `pyproject.toml` arbetsflöde och testa installationen av det byggda
artefaktet i en ren miljö. Anta inte att en påhittad import av
`mcp_tools` eller `mcp_server` paket implementerar MCP-SDK:t. Det officiella SDK-
beroende som används här är `mcp`.

Den här övningen publicerar inget paket, skickar inte in någon registerpost och distribuerar
ingen fjärrtjänst. Publicering kräver en egen paketidentitet, autentiseringsuppgifter
och granskning av utgåvan. Lägg aldrig autentiseringsuppgifter i källkod eller loggar.

### Använd det befintliga MCP Registry

Det [officiella MCP Registry](https://modelcontextprotocol.io/registry/about)
tillhandahåller redan upptäckt av servermetadata. Det pekar på paket eller fjärrservrar;
det är inte en pakethanterare eller ett register över enskilda verktygsanrop.
Det dokumenteras för närvarande som en förhandsversion, så kontrollera det aktuella schemat och
[publiceringsguiden](https://modelcontextprotocol.io/registry/quickstart)
innan du skickar in metadata.

För ett gemenskapsprojekt kan du överväga att förbättra dokumentationen eller skapa en
skrivskyddad katalog utifrån dess dokumenterade API. Förväxla inte en CRUD-demo i minnet
med ett produktionsregister. Publicering och borttagning kräver identitetsverifiering,
auktorisering, beständig lagring, skydd mot missbruk och en
driftansvarig. En registerpost ersätter inte en granskning av servern.

### Laboration: upptäckt är inte samma sak som tillit

[Upptäckt är inte samma sak som tillit](discover-vs-trust/README.md) (45–60 min,
plus en valfri tilläggsövning på 15 minuter) jämför en registerpost, ett Server
Card, `server/discover`, och en `tools/list`Du validerar en lokal `server.json`
mot ett låst schema och dess paketmetadata, låser verktygsdefinitioner så att en
ändrad beskrivning kräver nytt godkännande och håller upptäckt åtskild från
behörighet. Jämförelsen av [tillägg](discover-vs-trust/extensions-comparison.md)
märker Skills, Server Cards och Events med deras publicerade livscykelstadium.
Inget publiceras i ett verkligt register.

## Samarbete och bästa praxis för delning

Håll pull-förfrågningar avgränsade och bemöt granskning konstruktivt. En bra
granskning kontrollerar:

- **Tydlighet:** kan en annan bidragsgivare installera och förstå exemplet?
- **Korrekthet:** täcker testerna verkligt protokollbeteende och felvägar?
- **Kompatibilitet:** är SDK, körmiljö och protokollrevision tydligt angivna?
- **Behörigheter:** är dataåtkomst, externa anrop och bieffekter tydliga?
- **Fullständighet:** är beroenden, begränsningar och kommandon dokumenterade?

Rapportera säkerhetsproblem privat enligt målprojektets säkerhetspolicy.
Publicera inte icke offentliggjorda uppgifter, token, privata CSV-data eller känsliga
reproduktionsloggar i ett offentligt ärende eller en PR.

## Viktiga slutsatser

- Välj rätt kodförråd och följ dess aktuella bidragsprocess.
- Använd officiella SDK-API:er och ange ärligt vilka exempel som är framtagna för kursen.
- Testa lyckade operationer och fel via den verkliga transporten.
- Dela reproducerbara belägg, inte påståenden om att oprövade exempel fungerar.
- Håll paketdistribution, serverupptäckt och verktygsanrop åtskilda.

## Kontrollera att du förstått

1. Var skulle du rapportera
   problemet, och vilka underlag skulle hjälpa en underhållare att återskapa det?
2. Varför är en post i ett register inte ett bevis på att en server är säker att köra?
3. Varför begär exemplet uttryckligen `server/discover`?

<details>
<summary>Föreslagna svar</summary>

1. Använd serverns ärendehanterare och ta med dess version, ett litet och icke-känsligt
   indata, det förväntade resultatet, det faktiska resultatet och stegen för att återskapa problemet.
2. En post beskriver en server; den validerar inte oberoende serverns kod,
   behörigheter, underhåll eller kompatibilitet.
3. Begäran kontrollerar den faktiska serverns annonserade versioner och funktioner,
   i stället för att förlita sig på klientens lokalt skapade upptäcktsresultat.

</details>

Öva genom att köra den [valfria CSV-övningen](samples/python/README.md), och
prova sedan förbättringen i [Utöka verktyget](#extend-the-tool). Om du delar en
ändring följer du målprojektets riktlinjer för bidrag.

## Ytterligare resurser

- [Python SDK `v2.3.0` källkod](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Bidragsguide för Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP-communityprojekt](https://github.com/topics/model-context-protocol)

## Nästa steg

Föregående: [Avancerade ämnen](../05-AdvancedTopics/README.md) |
Valfri övning: [Lokalt CSV-exempel](samples/python/README.md) |
Nästa: [Lärdomar från den tidiga användningen](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->