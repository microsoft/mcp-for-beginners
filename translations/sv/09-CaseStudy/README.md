# MCP i praktiken: verkliga fallstudier

[![MCP i praktiken: verkliga fallstudier](../../../translated_images/sv/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klicka på bilden ovan för att se videon till den här lektionen)_

Model Context Protocol (MCP) förändrar hur AI-applikationer interagerar med data, verktyg och tjänster. I det här avsnittet presenteras verkliga fallstudier som visar praktiska tillämpningar av MCP i olika företagsscenarier.

## Översikt

I det här avsnittet visas konkreta exempel på MCP-implementeringar och hur organisationer använder protokollet för att lösa komplexa affärsutmaningar. Genom att studera fallbeskrivningarna får du insikt i MCP:s mångsidighet, skalbarhet och praktiska fördelar i verkliga situationer.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Externa servrar kan ha stöd för en annan revision; kontrollera kompatibiliteten
innan du ansluter. Dokumentationsexemplet lokalt stöder målrevisionen.

## Så tar du dig igenom fallstudierna

Efter [modul 8](../08-BestPractices/README.md), börja med
[dokumentationsfallstudien](./docs-mcp/README.md): den offlinebaserade övningen kräver Python
men inget molnkonto. Välj sedan en fallstudie som intresserar dig. De andra fallstudierna
är främst undersökningar av design; deras valfria arbetsflöden i realtid kräver
externa tjänster och kan medföra kostnader.

| Fallstudie | Det här får du öva på | Nivå och tidsåtgång |
|---|---|---|
| [Dokumentationshämtning](./docs-mcp/README.md) | Kör en lokal klient och jämför offline-resultat med aktuell dokumentation. | Medelsvår, 45–90 minuter |
| [Reseagenter](./travelagentsample.md) | Följ en begäran genom en applikation och MCP-verktyg. | Medelsvår, 20–40 minuter |
| [Azure DevOps och YouTube](./UpdateADOItemsFromYT.md) | Utforma en godkänd uppdatering med kontrollerad revision. | Medelsvår, 20–40 minuter |
| [API Management](./apimsample.md) | Exponera en REST-åtgärd som ett verktyg och fundera över åtkomstkontroller. | Medelsvår, 20–40 minuter |
| [Publicering i sociala medier](./publora-social-publishing.md) | Utforma skyddsåtgärder för ett verktyg som ändrar externa data. | Medelsvår, 20–40 minuter |
| [GitHub MCP-katalogen](#7-github-mcp-registry--accelerating-agentic-integration) | Utvärdera en integration innan du litar på den. | Medelsvår, 20–40 minuter |

Tidsuppskattningarna omfattar inte installation, nedladdningar, kontoinställningar eller
etablering av molnresurser. Indexet är till för navigering, inte en extra tidsbestämd lektion.
Innan du börjar, genomför kärnövningarna för server och klient i
[modul 3](../03-GettingStarted/README.md) och repetera
[säkerhet](../02-Security/README.md). En MCP- *värd* är applikationen som
använder en MCP-klient för att kommunicera med en server; ett *verktyg* är en åtgärd som
servern exponerar. Se [grundläggande begrepp](../01-CoreConcepts/README.md) för en repetition.

## Viktiga lärandemål

När du utforskar de här fallstudierna kommer du att:

- Förstå hur MCP kan användas för att lösa specifika affärsproblem
- Lära dig om olika integrationsmönster och arkitektoniska metoder
- Känna igen bästa praxis för att implementera MCP i företagsmiljöer
- Få insikt i de utmaningar och lösningar som förekommer i verkliga implementeringar
- Identifiera möjligheter att tillämpa liknande mönster i dina egna projekt

## Utvalda fallstudier

### 1. [Azure AI-reseagenter – referensimplementation](./travelagentsample.md)

Följ en reseförfrågan genom en applikationsorkestrerare och MCP-verktyg som
driftsätts oberoende av varandra. Orkestreraren samordnar agenterna; MCP utgör
gränsen mellan klient och server för verktygen.

### 2. [Uppdatera Azure DevOps-arbetsobjekt med YouTube-data](./UpdateADOItemsFromYT.md)

Planera en godkänd uppdatering av ett Azure DevOps-arbetsobjekt med hjälp av
antalet visningar på YouTube. Granska källan, antalet, tidsstämpeln och objektets revision före varje skrivning.

### 3. [Dokumentationshämtning i realtid med MCP](./docs-mcp/README.md)

Kör en Python-klient mot en lokal, utvald dokumentationsserver. Du kan även
jämföra resultatet med en aktuell sökning i Microsoft Learn med uttrycklig
kompatibilitet med äldre versioner.

### 4. [Interaktiv studieplansgenerator med MCP](./docs-mcp/README.md)

I samma dokumentationsfall anger du ett ämne och en tidsperiod för att skapa veckovisa
avsnitt utifrån sökresultat. Resultatet är inte ett LLM-genererat svar eller en
verifierad certifieringskursplan.

### 5. [Dokumentation i redigeraren med MCP-server i VS Code](./docs-mcp/README.md)

Samma dokumentationsfall innehåller en valfri genomgång i VS Code. Konfigurera
fjärrservern, begär en skrivskyddad sökning och kontrollera källorna.

### 6. [Skapa en APIM MCP-server](./apimsample.md)

Välj en API-åtgärd att exponera som ett verktyg och fundera över åtkomstkontroller.
En valfri genomgång använder Azure API Management (APIM), vilket kan medföra kostnader.

### 7. [GitHub MCP Registry – snabbare agentbaserad integration](https://github.com/mcp)

GitHub MCP-katalogen hjälper dig att hitta serverintegrationer.

#### Översikt
Servrar ansluter applikationer till externa verktyg och data. En katalog kan hjälpa
dig att hitta kandidater, men den fastställer inte att de är säkra eller kompatibla.

#### Problemformulering
Servrar skiljer sig åt vad gäller utgivare, behörigheter, kvalitet och vilken protokollversion de stöder.
En okänd integration behöver granskas innan du ansluter den.

#### Lösningsarkitektur
Granska katalogposten samt utgivarens källkod och installationsanvisningar. Kontrollera
begärda behörigheter och kompatibilitet med klienten innan du ansluter.

#### Potentiella fördelar
Katalogposter kan göra konfigurationsuppgifter lättare att hitta. De är utgångspunkter
för utvärdering, inte rekommendationer.

#### Strategiskt värde
Dokumentera vilken version och vilka behörigheter du granskade så att någon annan kan
upprepa utvärderingen.

#### Prova själv: Utvärdera en katalogpost

Öppna [GitHub MCP-katalogen](https://github.com/mcp), välj en katalogpost
och dokumentera dess utgivare, källkodsförråd, begärda behörigheter och
dokumenterade protokollversion. Installera den inte i den här övningen. Om någon av
uppgifterna saknas markerar du den som okänd och granskar utgivarens
dokumentation innan du ansluter. En katalogpost är ett hjälpmedel för att hitta integrationer, inte
ett bevis på att en server är säker eller stöder en viss protokollrevision.

### 8. [Publicera på sociala nätverk med en agent](./publora-social-publishing.md)

Den här fallstudien utforskar en **fjärransluten MCP-server med skrivbehörighet** – en vars verktyg
kan utföra externa åtgärder – med publicering i sociala medier som exempel. Den
behandlar ett utkast, mänskligt godkännande och schemaläggning utan att ett riktigt inlägg krävs.

Fundera över behörigheter, mänskligt godkännande, säkra omförsök och isolerad testning.
Verktygsannoteringar är vägledande, inte behörighetskontroller.

## Slutsats

De här fallstudierna visar olika användningsområden för MCP: läsa dokumentation, ansluta
befintliga API:er och samordna arbete som kan ändra externa data. Använd
mönstren som utgångspunkter, inte som certifieringar av produktionsberedskap.
Verifiera den valda protokollrevisionen, SDK:n, leverantörens beteende och behörighetsstyrningen
i den miljö där du tänker köra varje integration.

## Ytterligare resurser

- [GitHub-arkivet för Azure AI-reseagenter](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP-verktyg](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP-verktyg](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP-server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry – snabbare agentbaserad integration](https://github.com/mcp)
- [MCP-communityns exempel](https://github.com/microsoft/mcp)

## Kontrollera dina kunskaper

Välj en fallstudie och förklara vilken applikation som samordnar arbetet, vilken
åtgärd som är ett MCP-verktyg och vilken behörighet verktyget behöver. I
dokumentationsfallet anropar till exempel Python-klienten ett skrivskyddat sökverktyg;
servern samordnar inte en studieplan.

## Vad händer härnäst

- Föregående: [Modul 8: Bästa praxis](../08-BestPractices/README.md)
- Börja: [Dokumentationshämtning](./docs-mcp/README.md)
- Efter fallstudierna: [Modul 5: Avancerade ämnen](../05-AdvancedTopics/README.md)
- Valfri senare labb: [Modul 10: AI-arbetsflöden](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->