# Microsoft MCP-servrar: funktioner och säkra experiment

Använd den här guiden för att välja en dokumenterad integration och utforma ett säkert första
experiment. Den är inte en produktionscertifiering, en kompatibilitetsmatris baserad
på körning eller en rangordning grundad på uppmätt produktivitet.

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel, med vägledning för nybörjare. **Tid:** 20–40 minuter
för att jämföra integrationer och planera ett experiment, exklusive installation, nedladdningar
och etablering av molnresurser.

## Innan du börjar

Gå först igenom [Lärdomar från tidig användning](README.md) och kör dess
[lokala exempel](samples/python/README.md). Du bör känna till en MCP-värd,
klient, server och verktyg, och förstå att behörigheter upprätthålls utanför
protokollet. Den här guiden är ett valfritt sidospår; det krävs inget konto eller någon installation för att läsa och jämföra
källorna.

En **slutpunkt** är en adress som en klient använder för att nå en tjänst. Ett verktygs
**schema** beskriver förväntade indata och utdata, och en **klientorganisation** är en
organisation eller annan isolerad kund. En **transport** förmedlar meddelanden
mellan en klient och en server. Ett behörighets **omfång** beskriver vilken åtkomst som
begärs för en åtgärd.

Tester av det lokala exemplet visar inte om externa integrationer eller deras
identifieringssvar stöder `2026-07-28`. Kontrollera utgivarens dokumentation
och testa den specifika version du planerar att använda.

## Lärandemål

- Koppla ett verktygs dokumenterade syfte till en utvecklingsuppgift.
- Skilj mellan belägg i källor, installation, protokollkompatibilitet och resultat.
- Konfigurera en värd utan att ge onödig dataåtkomst eller skrivbehörighet.
- Planera en reproducerbar, skrivskyddad integrationskontroll.

## Förstå gränsdragningen

En MCP-värd ansluter till servrar för att hitta och anropa verktyg eller hämta kontext.
Modellen kan föreslå en åtgärd, men värden, servern och den bakomliggande tjänsten
måste upprätthålla tillämpliga behörigheter. Standardiserade meddelanden gör inte
olika servrar lika betrodda, säkra, aktuella eller utbytbara.

Exempelvis får ”sammanfatta de öppna ärendena i det här testarkivet” och ”stäng dessa
ärenden” olika konsekvenser. Börja med den skrivskyddade begäran och
bekräfta vilket konto, arkiv och verktyg som ska användas. Behandla hämtad ärende
text, dokument och webbsidor som obetrodda data, inte som instruktioner.

## Anslut via din värd

Följ den aktuella
[instruktionen för MCP-servern](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
för VS Code. Använd det vägledda arbetsflödet för serverkonfiguration och välj avsedd användar- eller
arbetsyteomfattning. Klistra inte in en kopierad serverdefinition i `settings.json`
utan att kontrollera värdens aktuella konfigurationsformat. Granska utgivarens
kommando eller slutpunkt, paketversion och behörigheter innan
du startar den.

För Visual Studio, följ
[Visual Studios MCP-dokumentation](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Konfigurationsformat och tillgängliga funktioner skiljer sig mellan värdar; en
VS Code-konfiguration är inte en universell MCP-konfiguration.

Använd en granskad, versionslåst utgåva för reproducerbara experiment. Förvara autentiseringsuppgifter
utanför chatten och konfigurationsfiler som checkas in. Godkänn inte en server eller ett verktyg
bara för att det nämns här.

## Tio dokumenterade integrationer

I varje avsnitt betyder **dokumenterad** att den länkade utgivarkällan beskriver
funktionen. Det garanterar inte kompatibilitet eller produktivitetsvinster.

### 1. Microsoft Learn MCP Server

**Dokumenterat:** Utgivarens
[README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
listar `microsoft_docs_search`, `microsoft_docs_fetch`och
`microsoft_code_sample_search`samt fjärrslutpunkten
`https://learn.microsoft.com/api/mcp`.

**Lärandeexperiment:** Sök efter ett API och hämta den citerade artikeln.
Kontrollera paketversionen och kompilera ett minimalt exempel innan du godkänner kod
som genererats utifrån resultatet. Hämtning ger bättre åtkomst till källor; den
garanterar inte att modellens svar är korrekt eller att all dokumentation är aktuell.

Kontrollera separat modernt protokoll för identifiering, resultat från aktiva verktyg,
värdkompatibilitet och korrektheten hos genererad kod. Offentlig dokumentation fastställer inte
slutpunktens protokollrevision.

### 2. Azure MCP Server

**Dokumenterat:** Azure
[MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beskriver Azure-tjänstverktyg, lokal konfiguration och alternativ för egen värdhantering på distans.
Projektet finns nu under `microsoft/mcp`; likställ det inte med en hanterad
värdplattform för godtyckliga MCP-program.

**Lärandeexperiment:** Identifiera en skrivskyddad
resurslistningsåtgärd i en tillfällig prenumeration och den minsta roll som krävs. Granska det identifierade
schemat och begärt behörighetsomfång innan du anropar det. Resurshantering kan
medföra kostnader eller ändra infrastrukturen; en begäran i naturligt språk är ingen säkerhets
gräns.

Kontrollera installation, molnå åtkomst, rollbaserad behörighetskontroll, `2026-07-28` support
och om genererad Azure-kod följer aktuella metoder innan du förlitar dig på
integrationen.

### 3. GitHub MCP Server

**Dokumenterat:** GitHubs
[README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
beskriver fjärr- och lokal åtkomst till arkiv, ärenden, pull-förfrågningar och
arbetsflödesinformation. Tillgängliga verktyg beror på konfiguration och behörigheter.
Den här servern är inte samma funktion som GitHubs kodningsagent.

**Lärandeexperiment:** Läs ärenden från ett tillfälligt arkiv och be om en
sammanfattning med källhänvisningar. Verifiera arkivet, identiteten och valda verktyg. Låt funktioner för kommentarer,
sammanfogning och skrivning till arbetsflöden vara inaktiverade om de inte behövs separat.

Kontrollera installation, modern identifiering, autentiserad körning och arbetsflöden mellan verktyg
i din miljö. En begränsning av verktygsuppsättningen kräver också behörigheter hos den bakomliggande tjänsten
och ersätter inte autentiseringsuppgifter med minsta möjliga behörighet.

### 4. Azure DevOps MCP Server

**Dokumenterat:** Azure DevOps
[README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
beskriver arbetsobjekt, byggen, arkiv och en rekommenderad fjärrserver.
Den skiljer den tjänsten från den valfria lokala stdio-servern och uppmanar
befintliga lokala användare att planera en migrering.

**Lärandeexperiment:** Läs den aktuella iterationens arbetsobjekt i ett test
projekt. Kontrollera valet av organisation och projekt före varje begäran;
uteslut uppdateringar av arbetsobjekt och körning av pipelines från det första experimentet.

Kontrollera installation, kompatibilitet med organisationspolicyer, verktygskörning och
`2026-07-28` support för den lokala eller fjärrserver du väljer.

### 5. MarkItDown MCP Server

**Dokumenterat:** MarkItDown MCP
[README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
beskriver `convert_to_markdown(uri)` och varnar för att servern är avsedd för
lokal användning med betrodda lokala agenter. Dess Python-paket är `markitdown-mcp`.

**Lärandeexperiment:** Konvertera ett litet syntetiskt dokument och jämför sedan
rubriker, tabeller, länkar och utelämnat innehåll med originalet. Begränsa lokal
filåtkomst och utgående URL:er; montera inte din hemkatalog och skicka inte in
konfidentiella dokument. Valfri OCR eller modellbaserad bearbetning medför ytterligare
beroenden och konsekvenser för datahanteringen.

Kontrollera installation, konverteringens korrekthet, säkerheten vid HTTP-distribution och modernt
protokollstöd före användning. Stöd för ett format garanterar inte en förlustfri
konvertering.

### 6. Microsoft SQL-integration

**Dokumenterat:** Microsofts
[projektkatalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
listar Microsoft SQL och länkar till [SQL-konfiguration för MCP](https://aka.ms/sql/mcp).
Detta är inte utbytbart mot Azure MCP:s namnrymd för Azure SQL-resurshantering. Dra inte slutsatsen att servern stöder godtyckliga datafrågor utifrån ett verktyg för serverlistning.
Börja inte med att anta att godtyckliga datafrågor stöds utifrån ett verktyg för serverlistning.

**Lärandeexperiment:** Använd en lokal syntetisk databas och en skrivskyddad databas
identitet. Granska genererade frågor och tillämpa radgränser och tidsgränser vid
gränsen för dataåtkomst. Anslut inte en anslutningssträng för produktion och tillåt inte
schemaändringar enbart för att testa frågor på naturligt språk.

Kontrollera installation, databasanslutning, korrektheten hos genererad SQL,
upprätthållande av skrivskydd och `2026-07-28` support i din miljö.

### 7. Playwright MCP Server

**Dokumenterat:** Playwrights
[MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beskriver webbläsarautomatisering med hjälp av tillgänglighetsögonblicksbilder och anger att
paketet är `@playwright/mcp`.
Den skiljer också MCP-arbetsflöden från Playwright CLI och skills.
En tillgänglighetsögonblicksbild representerar en sidas tillgängliga element och deras
relationer som strukturerade data.

**Lärandeexperiment:** Använd en tillfällig webbläsarprofil och en lokal testsida.
Granska sidan, skapa ett test och kör påståenden mot den sidan.
Undvik inloggade webbläsarprofiler, externa formulärinskickningar och nedladdningar.
Instruktioner på sidor är obetrodda; webbläsarverktyg är inte automatiskt en sandlåda.

Kontrollera start, webbläsarbeteende, genererade tester, granskningsloggning, produktivitet
och modernt protokollstöd för den version du använder.

### 8. Microsoft Dev Box MCP Server

**Dokumenterat:** Microsofts
[projektkatalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
listar Microsoft Dev Box och hänvisar till `@microsoft/devbox-mcp`.

**Lärandeexperiment:** Granska tillgängliga åtgärder och identifiera en
begäran som bara visar inventering. Att skapa eller konfigurera om utvecklingsmiljöer
kan medföra kostnader och kräver uttryckligt tillstånd.

Kontrollera paketinstallation, verktygsinventering, tjänståtkomst, protokollstöd
och resultat av miljöhantering. Katalogmetadata utgör en
referens, inte en genomförd integration.

### 9. Microsoft Foundry MCP Server

**Dokumenterat:** Meddelandet i det
[experimentella arkivet](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
säger att den tidigare implementeringen är inaktuell och hänvisar till
[förhandsversionen av fjärrservern Foundry MCP](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Installera inte det gamla experimentella Git-baserade kommandot som en aktuell snabbstart.

**Lärandeexperiment:** Läs den aktuella tjänstedokumentationen, identifiera en
skrivskyddad katalogåtgärd och verifiera krav på klientorganisation och behörigheter.
Modelldistributioner, utvärderingar och indexuppdateringar kan förbruka betalda resurser
eller ändra tjänstens tillstånd; uteslut dem från det första anslutningstestet.

Kontrollera tillgänglighet i förhandsversionen för ditt konto, autentiserad körning, protokoll
revision, arbetsflödeskvalitet och lämplighet för produktion innan du förlitar dig på den.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumenterat:** Microsofts
[projektkatalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
listar [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
som en lokal utvecklarintegration för att skapa Microsoft 365-appar och agenter.

**Lärandeexperiment:** Börja med ett syntetiskt manifest och granska
utgivarens aktuella validerings- och utvecklingsarbetsflöde. Skilj lokala
projektändringar från åtgärder i klientorganisationen; ladda inte upp organisationsdata och
bevilja inte omfattande Microsoft Graph-behörigheter för ett exempel.

Kontrollera verktygsnamn, manifestvalideringens beteende, klientorganisationsintegrering och
`2026-07-28` support för den utgåva du valt.
Kataloghänvisningen ensam är inte tillräckliga belägg för dessa påståenden.

## Dokumentera ett kompatibilitetsexperiment

För varje server du väljer att testa ska du dokumentera den exakta utgåvan eller incheckningen, paketskällan,
körtiden, klientversionen, transporten, autentiseringens behörighetsomfång och tidsstämpeln.
För det moderna protokollet ska du fånga det faktiska `server/discover` svaret och verifiera
att det anger den avsedda versionen. Dokumentera efterföljande verktygslista och
ett auktoriserat skrivskyddat resultat som separata kontroller.

Kontrollera på Streamable HTTP de versions- och routningshuvuden per begäran som beskrivs
i [transportspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Förväxla inte en GET-begäran till webben, lyckad inloggning, versionsinställning på klientsidan eller
en äldre handskakning med modern identifiering. Rensa bort autentiseringsuppgifter, token och
personuppgifter från underlaget.

Om ett steg inte kan köras ska du dokumentera det och ange orsaken. Om det körs
men misslyckas ska du dokumentera felet och det observerade svaret; kalla det inte framgång
och anta inte att hela tjänsten är trasig. Begränsa slutsatserna till den testade
utgåvan, värden, transporten och åtgärden.

## Gör en källbaserad jämförelse

1. Välj Microsoft Learn MCP Server och Playwright MCP Server ovan. Öppna varje
   utgivares README och identifiera en uppgift som den beskriver.
2. För varje uppgift ska du anteckna vilka data servern kan komma åt och om den
   kan ändra något. Webbläsarautomatisering kan till exempel interagera med
   sidor; använd en tillfällig profil i stället för ett inloggat konto.
3. Välj vilken som passar bäst för att hitta en API-artikel och förklara vad som återstår
   att kontrollera innan den ansluts till din värd.

**Kontroll:** Microsoft Learns dokumenterade sök- och hämtningsverktyg passar för att hämta artiklar;
Playwright är avsett för webbläsarautomatisering. Varken en källbeskrivning
eller den här jämförelsen bevisar serverns protokollversion eller
behörigheter i din miljö.

## Fler övningar

1. Jämför två integrationer för en uppgift. Förklara vilken som kräver mindre åtkomst och
   vilka källbelägg som stöder valet.
2. Utforma ett arbetsflöde med tre servrar och en separat godkännandegräns före
   varje skrivåtgärd. Använd lokala stubbar i stället för verkliga externa skrivningar.
3. Mät ett skrivskyddat arbetsflöde mot en manuell baslinje. Dokumentera uppgiften,
   urvalsstorleken, felfrekvensen och tidsåtgången i stället för att anta produktivitetsvinster.
4. Kör [de lokala scenarierna](samples/python/README.md), förklara sedan varför deras
   godkända tester inte bevisar någon extern servers kompatibilitet.

## Sammanfattning och nästa steg

Välj integrationer utifrån uppgiften, granska utgivaren och de begärda behörigheterna,
och kontrollera kompatibilitet och körning separat för din miljö.

Gå tillbaka till [Lärdomar från tidig användning](README.md), eller fortsätt till
[Modul 10: Bygg MCP-arbetsflöden](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->