# Avancerade ämnen i MCP

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-exemplen använder **3.13.17** och den officiella `mcp` SDK:n **2.3.0**.
OAuth-exemplet använder Java **25.0.5.1+2**, Spring AI **2.1.0**, och MCP Java
SDK **2.2.0**. Se [körbara exempel](./samples/README.md) för alla leverantörsversioner
och [OAuth-konfiguration](./mcp-oauth2-demo/README.md) för Maven- och Spring Boot-versioner.

[![Avancerad MCP: säkra, skalbara och multimodala AI-agenter](../../../translated_images/sv/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Välj bilden för att se lektionens video.

Utforska multimodal integration, skalbarhet, säkerhet och företags
integration i Model Context Protocol (MCP) -applikationer.

## Var den här modulen passar in

Modulnumren anger inte i vilken ordning du ska läsa alla lektioner. Gå tillbaka till
det här indexet vid två tillfällen under den guidade resan:

1. **Steg 3: auktorisering.** Slutför [modul 02 om säkerhet](../02-Security/README.md)
   och [enkel autentisering](../03-GettingStarted/11-simple-auth/README.md).
   Gå sedan igenom [OAuth](./mcp-oauth2-demo/README.md) och
   [Microsoft Entra ID](./mcp-security-entra/README.md), i den ordningen. Gå tillbaka
   till [testning](../03-GettingStarted/08-testing/README.md) och distribution.
2. **Steg 5: avancerade ämnen.** Efter [modul 09](../09-CaseStudy/README.md),
   går du tillbaka hit och väljer de andra lektionerna som passar dina mål. Börja med
   [integration](./mcp-integration/README.md), eller välj ett ämne i tabellen.

Lektionerna om OAuth och Entra är på mellannivå; de övriga lektionerna är avancerade.
Räkna med **60–120 minuter per lektion**, exklusive konfiguration, nedladdningar
och etablering av molnresurser. Indexet är till för navigering, inte för en tidsatt lektion.

## Översikt

Använd de lokala exemplen för att lära dig hur protokollet fungerar och utvärdera sedan identitet,
tjänsttillgänglighet och kapacitet separat innan driftsättning.

De körbara lektionerna använder modern upptäckt och metadata per begäran utan någon
initieringshandskakning eller protokollsession. Föråldrade exempel med Roots och Sampling
har ersatts med explicit kontext och direkta anrop till leverantörer.
Tasks är en valfri utökning, inte en experimentell kärnfunktion.
En begäran med flera rundresor (MRTR) låter en server begära ytterligare indata och
klienten försöka åtgärden igen med svaret.

## Lärandemål

När lektionen är klar kommer du att kunna:

- implementera multimodala funktioner i MCP-ramverk
- utforma skalbara MCP-arkitekturer för scenarier med hög belastning
- tillämpa bästa praxis för säkerhet i linje med MCP:s säkerhetsprinciper
- integrera MCP med företagets AI-system och ramverk
- optimera prestanda och tillförlitlighet i produktionsmiljöer

## Lektioner och exempelprojekt

| Länk | Titel | Beskrivning |
| ------ | ------- | ------------- |
| [5.1 Integration med Azure](./mcp-integration/README.md) | Integrera med Azure | Lär dig integrera din MCP-server i Azure |
| [5.2 Multimodalt exempel](./mcp-multi-modality/README.md) | MCP-exempel för multimodalitet | Exempel på ljud, bilder och multimodala svar |
| [5.3 MCP OAuth2-exempel](./mcp-oauth2-demo/README.md) | OAuth2-demo | Lokal resursbunden auktorisering och verkliga MCP-verktyg; distribution i Azure kräver separat konfiguration och validering. |
| [5.4 Explicit kontext](./mcp-root-contexts/README.md) | Explicit kontext | Skicka kontext via argument, resurs-URI:er och auktoriserade referenser som utfärdats av servern |
| [5.5 Routning](./mcp-routing/README.md) | Routning | Lär dig om olika typer av routning |
| [5.6 Anropa en modell direkt](./mcp-sampling/README.md) | Anropa en modell direkt | Ersätt föråldrad Sampling med begränsade, explicit konfigurerade anrop till leverantörer |
| [5.7 Skalning](./mcp-scaling/README.md) | Skalning | Lär dig om skalning |
| [5.8 Säkerhet](./mcp-security/README.md) | Säkerhet | Skydda din MCP-server |
| [5.9 Exempel på webbsökning](./web-search-mcp/README.md) | MCP för webbsökning | Python-MCP-server och -klient som integrerar med SerpAPI för webbsökning i realtid, nyheter, produktsökning och frågor och svar. Visar orkestrering av flera verktyg, integrering med externa API:er och robust felhantering. |
| [5.10 Strömning i realtid](./mcp-realtimestreaming/README.md) | Strömning | Strömning av data i realtid har blivit nödvändig i dagens datadrivna värld, där företag och applikationer behöver omedelbar tillgång till information för att kunna fatta beslut i tid. |
| [5.11 Webbsökning i realtid](./mcp-realtimesearch/README.md) | Webbsökning | Webbsökning i realtid: så förändrar MCP webbsökning i realtid genom att erbjuda ett standardiserat sätt att hantera kontext mellan AI-modeller, sökmotorer och applikationer. |
| [5.12 Autentisering med Entra ID för Model Context Protocol-servrar](./mcp-security-entra/README.md) | Autentisering med Entra ID | Microsoft Entra ID är en robust molnbaserad lösning för identitets- och åtkomsthantering som bidrar till att säkerställa att endast auktoriserade användare och applikationer kan interagera med din MCP-server. |
| [5.13 Integration med Microsoft Foundry Agent](./mcp-foundry-agent-integration/README.md) | Integration med Microsoft Foundry | Lär dig integrera Model Context Protocol-servrar med Microsoft Foundry-agenter för kraftfull verktygsorkestrering och AI-funktioner för företag med standardiserade anslutningar till externa datakällor. |
| [5.14 Kontextteknik](./mcp-contextengineering/README.md) | Kontextteknik | Framtida möjligheter med tekniker för kontextteknik i MCP-servrar, inklusive kontextoptimering, dynamisk kontexthantering och strategier för effektiv promptutformning i MCP-ramverk. |
| [5.15 Anpassad MCP-transport](./mcp-transport/README.md) | Anpassad transport | Lär dig implementera anpassade transportmekanismer för särskilda kommunikationsscenarier i MCP. |
| [5.16 Fördjupning i protokollfunktioner](./mcp-protocol-features/README.md) | Protokollfunktioner | Bemästra avancerade protokollfunktioner, bland annat förloppsaviseringar, avbrytning av begäranden, resursmallar och mönster för felhantering. |
| [5.17 Adversariellt resonemang med flera agenter](./mcp-adversarial-agents/README.md) | Adversariella agenter | Använd två agenter med motsatta ståndpunkter som delar en uppsättning MCP-verktyg för att upptäcka hallucinationer, synliggöra kantfall och ge mer välkalibrerade resultat genom strukturerad debatt. |
| [5.18 Agent med Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Valfritt – moln krävs.** Skapa en värdbaserad Python- eller .NET-agent som hämtar sina verktyg från en Microsoft Foundry Toolbox, fråga användaren innan verktyg som kräver godkännande används, lås Toolbox-versionerna och använd verktygssökning. Kräver Azure (betalda resurser). |
| [5.19 Betatillägg](./mcp-beta-extensions/README.md) | Tillägg | **Valfritt.** Jämför Skills, Server Cards och Events utifrån livscykelstadium och datum, och kör sedan ett lokalt Events-test med pollningsläge. Inget av detta är obligatorisk kärnfunktionalitet. |
| [5.20 Tasks-tillägg: returnera en uppgift, inte ett löfte](./mcp-tasks/README.md) | Tillägg | Förhandla om betatillägget Tasks, returnera en beständig uppgiftshanterare för ett långvarigt verktygsanrop och hämta sedan status, skicka indata med `tasks/update`, avbryt och återuppta efter en omstart. Tasks används inte utan att det uttryckligen aktiveras. |
| [5.21 Gateway-policy: auktorisera den begäran som gatewayen faktiskt vidarebefordrar](./mcp-gateway-policy/README.md) | Gatewayer | Kontrollera routning och `Mcp-Param-*` headrar mot brödtexten, auktorisera utifrån token, begär högre behörighetsomfång vid behov, vidarebefordra W3C-spårningskontext och försök säkert igen med skrivningar som gått förlorade. Python och TypeScript, med en valfri APIM-policy. |
| [5.22 Företagsautentisering: vem utfärdade den här tokenen och vem är den avsedd för?](./mcp-enterprise-auth/README.md) | Auktorisering för företag (valfritt) | Jämför användardelegering, klientautentiseringsuppgifter och utbytet Enterprise-Managed Authorization ID-JAG utifrån utfärdare och målgrupp, med enbart lokala utfärdare. Python, TypeScript. |
## Kör och validera

För de lokala Python-exemplen öppnar du PowerShell i `05-AdvancedTopics` och
skapar och aktiverar en virtuell miljö:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klienten skriver ut det valda protokollet, verktyg, en resurs och ett begränsat
observationsresultat. Testkommandot visar en sammanfattning av godkända/och underkända tester. Om en
PowerShell-princip hindrar aktivering använder du `.\.venv\Scripts\python.exe`
i stället för `python` i varje kommando. Om ett beroende inte kan installeras
kontrollerar du din Python-version och paketfelet innan du försöker igen.

I Windows med Python 3.13.14 fick stdio-klienten och den offlinebaserade anteckningsboken tidsgräns
under upptäckten utan `PYTHONUNBUFFERED=1`; när den angavs enligt exemplet kunde
båda köras. Den bakomliggande orsaken är okänd, och lösningen kan fungera
annorlunda med Python 3.13.17. Om upptäckten fortfarande överskrider tidsgränsen använder du
övningen med kö i samma process och rapporterar felet i stället för att betrakta körningen som
lyckad.

I [exempelindexet](./samples/README.md) kopplas varje lektion till körbar källkod.
Testerna använder faktiska officiella MCP-klienter med simulerade gränser mot/molnleverantörer.
Den [offlinebaserade anteckningsboken](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
kräver inga molnautentiseringsuppgifter. För agentintegrering använder du Python-bryggan
och den offlinebaserade protokollövningen.

**EJ VERIFIERAT:** Azure i drift/Foundry, externa identitetsleverantörer, SerpAPI
och brokerdistribution har inte testats här eftersom de nödvändiga resurserna
och autentiseringsuppgifterna inte var tillgängliga. Belastningsegenskaper har inte mätts;
mät dem för din distribution.
Syntetiska lokala data är tydligt märkta och används
aldrig som reservlösning i produktion. Lokala HTTP-exempel med aritmetik är inte säkra distributioner;
använd OAuth-exemplet för en skyddad transport och granska de aktuella
[auktoriserings](./mcp-security/README.md) kraven.

## Ytterligare referenser

För den senaste informationen om avancerade MCP-ämnen, se:

- [MCP-dokumentation](https://modelcontextprotocol.io/)
- [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-arkiv](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risker][owasp] -
  Säkerhetsrisker och motåtgärder
- [Sherpa-säkerhetsworkshop](https://azure-samples.github.io/sherpa/) -
  Praktisk säkerhetsutbildning

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Viktiga lärdomar

- Multimodala MCP-implementationer utökar AI-funktionerna bortom textbearbetning
- Skala företagsdistributioner med uppmätt horisontell och vertikal skalning
- Omfattande säkerhetsåtgärder skyddar data och säkerställer korrekt åtkomstkontroll
- Integrera Azure OpenAI och Microsoft Foundry genom tydliga avgränsningar
- Optimera arkitekturen och hantera resurser medvetet

## Övning

Utforma en MCP-implementation på företagsnivå för ett specifikt användningsfall:

1. Identifiera de multimodala kraven för ditt användningsfall
2. Beskriv säkerhetskontrollerna som behövs för att skydda känsliga data
3. Utforma en skalbar arkitektur som klarar varierande belastning
4. Planera integrationspunkter med företagets AI-system
5. Dokumentera möjliga prestandaflaskhalsar och strategier för att begränsa dem

## Ytterligare resurser

- [Dokumentation om Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentation om Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Nästa steg

Börja i steg 3 med [OAuth](./mcp-oauth2-demo/README.md). Börja i steg 5 med
börja med [integration](./mcp-integration/README.md) eller använd lektionstabellen
för att välja ett avancerat ämne. När du har slutfört de ämnen du valt fortsätter du till
[bidrag från communityn](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->