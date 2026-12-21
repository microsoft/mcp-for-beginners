# Fallstudie: Azure AI Travel Agents

## Översikt

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
är ett referensprogram med flera agenter. Dess orkestrator tolkar en rese
förfrågan och anropar specialiserade verktyg via MCP-klienter. MCP standardiserar dessa
verktygsinteraktioner; det samordnar inte i sig agenter och lagrar inte konversationer.

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Tid:** 20–40 minuter, exklusive förberedelser, nedladdningar,
och etablering av molnresurser. Gå först igenom [dokumentationsfallet](./docs-mcp/README.md)
. Den här undersökningen kräver en webbläsare och den länkade källkoden. Det är valfritt
att köra programmet.

En *orkestrator* är programkod som samordnar steg. En MCP-klient
ansluter programmet till en server, som exponerar åtgärder som kallas verktyg.

Den här beskrivningen följer det ursprungliga
[README-dokumentet vid revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
granskat den 3 december 2026. Det externa programmets kompatibilitet med
MCP 2026-07-28 har inte verifierats här. En arkitekturbeskrivning är inget bevis på
protokollstöd eller produktionsberedskap.

## Lärandemål

- Skilj mellan programmets orkestrering och åtkomst till MCP-verktyg.
- Följ en användarförfrågan genom specialiserade tjänster och tillbaka till användargränssnittet.
- Jämför orkestreringsramverk samtidigt som verktygsgränssnittet hålls konsekvent.
- Identifiera var distribution, identitet, modellinferens och observerbarhet hör hemma.

## Arkitektur

![Användargränssnitt för reseprogrammet, orkestratorer och fristående MCP-verktygsservrar](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

I den ursprungliga dokumentationen beskrivs tre fristående orkestreringsalternativ:
**LangChain.js**, **LlamaIndex.TS**, och **Microsoft Agent Framework**. Varje
orkestrator samordnar agenter och MCP-klienter. MCP-servrar implementeras
fristående i Python, Node.js, Java och .NET.

De dokumenterade agenternas ansvarsområden är:

| Komponent | Ansvar |
|---|---|
| Tolkning av kundförfrågan | Hämta resepreferenser från användarens förfrågan. |
| Rekommendation av resmål | Föreslå resmål baserat på dessa preferenser. |
| Reseplanering | Sammanställa en resplan och reseupplägg. |
| Echo Ping | Tillhandahålla ett litet MCP-serverexempel för anslutningskontroller. |

Containrar stöder distribution till Azure Container Apps. I det ursprungliga README-dokumentet
beskrivs även instrumentering med OpenTelemetry och Aspire Dashboard. Orkestratorn,
modellprovidern och MCP-servrarna är separata delar: ett byte av
modellslutpunkt behöver inte ändra ett verktygs indataschema.

Utgå inte från att varje distribution omfattar Azure AI Search, att en MCP
server hanterar konversationen eller att identitetskontroller är aktiverade bara
för att programmet körs i Azure. Kontrollera den valda ursprungliga varianten
och distributionskonfigurationen för att fastställa dessa egenskaper.

## Följ en reseförfrågan

Tänk dig förfrågan: ”Planera ett tredagarsbesök i Paris med museer och
kollektivtrafik.”

1. Användargränssnittet skickar förfrågan till den valda programorkestratorn.
2. Komponenten för tolkning av förfrågan hämtar resmål, reslängd och
   preferenser. Värden behåller det konversationstillstånd som behövs.
3. Orkestratorn använder MCP-klienter för att anropa lämpliga verktyg för resmål och
   resplan. Varje server validerar sina verktygsargument självständigt.
4. Orkestratorn kombinerar verktygsresultat med modellutdata och skickar en plan
   till användargränssnittet.
5. Observerbarhet registrerar de enskilda anropen så att fel kan
   skiljas från en ofullständig eller ej stödd rekommendation.

Det här är ett konceptuellt händelseförlopp för de dokumenterade komponenterna, inte en
inspelad körning. Rese rekommendationer är inte bekräftade bokningar. Alla tillägg
som bokar eller betalar kräver uttryckligt godkännande och auktorisering på serversidan;
verktygsannoteringar är ledtrådar, inte mekanismer för behörighetskontroll.

## Praktisk undersökning

Använd den ursprungliga
[installations- och arkitekturdokumentationen](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
för den valda revisionen i stället för att kopiera ett gammalt distributionsskript.

1. Leta upp arkitekturdiagrammet i det länkade README-dokumentet och välj en
   orkestrator. Identifiera användargränssnittet, orkestratorn och verktygsservrarna i diagrammet.
2. Dokumentera hur Paris-förfrågan går från användaren till resplanstjänsten
   och tillbaka. Jämför med [det konceptuella händelseförloppet ovan](#follow-a-travel-request).
3. Valfritt: undersök den valda implementeringen för att följa ett verktygs schema och
   implementering. Dokumentera indata, utdata, datakällor och fel.
4. Om du kör det i din egen miljö ska du kontrollera den faktiska protokollrevisionen.
   För MCP 2026-07-28 skickar du en begäran med `2026-07-28` versionen i
   `_meta` (till exempel `server/discover`, och kontrollerar sedan `supportedVersions`),
   och listar och anropar ett skrivskyddat verktyg. En fungerande `initialize` handskakning visar
   endast äldre interoperabilitet, inte stöd för det aktuella protokollet.
5. Jämför samma verktygsgränssnitt i en annan orkestreringsvariant. Håll
   ramverksspecifikt tillstånd åtskilt från protokollmeddelanden och affärslogik.

Den ursprungliga lokala förhandsvisningen använder Docker Model Runner och en stor modell; den ingår
inte i modulens offlinebaserade Python-testsvit. Azure-distribution kan skapa
debiterbara resurser. Granska förutsättningar, kostnadsberäkningar, identitetsinställningar
och instruktioner för rensning innan du kör den.

Om en källsökväg har ändrats använder du det versionslåsta README-dokumentet ovan i stället för att anta
att den senaste grenen är identisk. Om en lokal modell eller container inte startar
kontrollerar du de ursprungliga förutsättningarna och loggarna; diagramövningen kräver inte
någon distribution.

## Kontrollera din förståelse

Vilken komponent samordnar agenter? Det gör orkestratorn; MCP förmedlar
verktygsförfrågningar mellan klient och server. En rekommendation är inte en bekräftad bokning.
För ett bokningsverktyg ska du kräva uttryckligt godkännande och tillämpa auktorisering på
servern, inte bara i prompten.

## Mönster som kan återanvändas

Behåll orkestreringen i programmet, exponera begränsade verktygsgränssnitt och
validera data vid servergränsen. Använd identitet och auktorisering för varje begäran
för skyddade HTTP-verktyg i stället för att förlita dig på en tidigare anslutning eller en
sessionsidentifierare. Föredra det
[aktuella MCP-auktoriseringsflödet](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
för skyddade fjärrservrar; hämta autentiseringsuppgifter för stdio från miljön.

Det här är designrekommendationer för din implementering, inte påståenden om att
alla ursprungliga varianter redan tillämpar dem.

## Referenser

- [Källkod för Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionshantering för MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Dokumentationsklient för modern MCP lokalt](./docs-mcp/solution/python/README.md)

## Vad händer härnäst

- Föregående: [Hämtning av dokumentation](./docs-mcp/README.md)
- Valfritt nästa fall: [Uppdatera Azure DevOps-objekt från YouTube](./UpdateADOItemsFromYT.md)
- Tillbaka till: [Översikt över fallstudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->