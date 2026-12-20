# MCP:s kärnbegrepp: värdar, klienter och servrar

**Föregående:** [Introduktion till MCP](../00-Introduction/README.md) ·
**Nästa:** [Revisionen från 2026-07-28](./mcp-2026-07-28.md)

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP:s kärnbegrepp](../../../translated_images/sv/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Välj bilden ovan för att se den valfria lektionsvideon. Den kan visa en
tidigare protokollrevision; använd den här lektionen för den aktuella begärandemodellen.

Model Context Protocol [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
tillhandahåller ett standardiserat sätt för program att ansluta till externa verktyg och
data. En stor språkmodell (LLM) kan föreslå att ett verktyg används, men
programmet avgör om begäran ska skickas och vad som ska delas.

**Förkunskaper:** Läs [introduktionen](../00-Introduction/README.md). Ingen
programmeringsmiljö, inget konto och ingen tidigare erfarenhet av MCP krävs för den
konceptuella övningen.

**Beräknad tid:** 20–40 minuter, exklusive installation och nedladdningar. Läs igenom
arkitekturen, serverprimitiverna, informationsflödet och de viktigaste slutsatserna, och
gör sedan övningen. Protokolldetaljerna och den språkspecifika koden är
valfritt referensmaterial; återkom till dem efter den första serverlektionen.

## Termer att känna till

- **Protokoll:** överenskomna regler för utbyte av meddelanden.
- **Värd:** programmet du använder. Dess **klient** skickar MCP-meddelanden till en
  **server**, ett program som tillhandahåller funktioner.
- **Transport:** hur meddelanden överförs. Standardinmatning/utmatning (stdio) ansluter
  lokala processer; Streamable HTTP skickar meddelanden via HTTP.
- **JSON-RPC:** ett format för begäranden och svar skrivna i JSON. Ett
  **schema** beskriver datans struktur och begränsningar, till exempel för verktygsindata.
- **Funktion:** en funktion som stöds. **Upptäckt** gör att en klient kan ta reda på vad en
  server stöder; en **URI** är en identifierare för en resurs.
- **Begäran med flera tur- och returresor (MRTR):** en begäran där servern returnerar ett
  resultat som kräver indata, varefter klienten kan försöka igen med de begärda uppgifterna.

## Viktiga lärandemål

När lektionen är slut kommer du att kunna:

- Förstå MCP:s klient-server-arkitektur.
- Identifiera värdars, klienters och servrars roller och ansvarsområden.
- Analysera kärnfunktionerna som gör MCP till ett flexibelt integrationslager.
- Förstå hur information flödar inom MCP-ekosystemet.
- Beskriva en säker verktygsbegäran och kontrollera din förståelse med ett exempel.

## MCP-arkitektur: en närmare titt

MCP-ekosystemet bygger på en klient-server-modell. Den här modulära strukturen gör det möjligt för AI-program att effektivt interagera med verktyg, databaser, API:er och kontextuella resurser. Låt oss dela upp arkitekturen i dess centrala komponenter.

I grunden följer MCP en klient-server-arkitektur där ett värdprogram kan ansluta till flera servrar:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP-värdar**: Program som VSCode, Claude Desktop, IDE:er eller AI-verktyg som vill komma åt data via MCP
- **MCP-klienter**: Protokollkomponenter som upprätthåller en logisk relation
  med en server; MCP- `2026-07-28` begäranden är inte beroende av en enda beständig
  anslutning eller session
- **MCP-servrar**: Lättviktiga program som vart och ett exponerar specifika funktioner via det standardiserade Model Context Protocol
- **Lokala datakällor**: Din dators filer, databaser och tjänster som MCP-servrar säkert kan komma åt
- **Fjärrtjänster**: Externa system som är tillgängliga via internet och som MCP-servrar kan ansluta till genom API:er.

MCP-specifikationen är en standard under utveckling som använder datum som versionsnummer
(formatet ÅÅÅÅ-MM-DD). Den aktuella stabila protokollversionen är **2026-07-28**
(kontrollerad den 3 december 2026). Se
[protokollspecifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktuell version:** MCP `2026-07-28` gör protokollet tillståndslöst på
> transportlagret genom att ta bort `initialize` handskakningen och protokollnivåns
> sessions-ID:n. Den formaliserar också ett ramverk för tillägg och fasar ut
> Roots, Sampling och Logging till förmån för nyare mönster. Se
> [Vad har ändrats i MCP: Specifikationen 2026-07-28](./mcp-2026-07-28.md)
> för en förklaring och vägledning för migrering. De valfria kodexemplen nedan
> är avsedda för `2026-07-28`; versionslektionen beskriver den historiska jämförelsen.

### 1. Värdar

I Model Context Protocol (MCP), **är värdar** AI-program som utgör det primära gränssnittet där användare interagerar med protokollet. Värdar samordnar flera MCP-servrar via dedikerade klienter, en logisk klientrelation per server. Exempel på värdar är:

- **AI-program**: Claude Desktop, Visual Studio Code, Claude Code
- **Utvecklingsmiljöer**: IDE:er och kodredigerare med MCP-integration  
- **Anpassade program**: Specialbyggda AI-agenter och verktyg

**Värdar** är program som samordnar interaktioner med AI-modeller. De:

- **Samordnar AI-modeller**: Kör eller interagerar med LLM:er för att generera svar och samordna AI-arbetsflöden
- **Hantera klientrelationer**: Skapa och hantera en MCP-klient för varje MCP-
  server som värden använder
- **Styra användargränssnittet**: Hantera konversationsflöde, användarinteraktioner och presentation av svar  
- **Upprätthålla säkerheten**: Styra behörigheter, säkerhetsbegränsningar och autentisering
- **Hantera användarens samtycke**: Hantera användarens godkännande av datadelning och körning av verktyg

### 2. Klienter

**Klienter** är protokollkomponenter som värden skapar för specifika MCP-
servrar. Detta är en logisk en-till-en-relation, inte ett krav på en
beständig nätverksanslutning. I MCP `2026-07-28`är varje begäran
fristående och kan hanteras av vilken serverinstans som helst.

**Klienter** är anslutningskomponenter i värdprogrammet. De:

- **Protokollkommunikation**: Skickar JSON-RPC 2.0-begäranden, till exempel `tools/call`, `resources/read`, och `prompts/get`; en användares chattmeddelande är inte i sig en MCP-begäran
- **Upptäckt av funktioner**: Använder `server/discover` för att ta reda på vilka funktioner en server stöder
  samt vilka protokollversioner och tillägg den stöder
- **Körning av verktyg**: Skickar verktygsanrop som värden har godkänt och returnerar resultaten till värden
- **Uppdateringar i realtid**: Anmäler sig till ändringsaviseringar som stöds med `subscriptions/listen`
- **Bearbetning av svar**: Avkodar protokollresultat; värden avgör vad som når modellen och användargränssnittet

### 3. Servrar

**Servrar** är program som tillhandahåller kontext, verktyg och funktioner till MCP-klienter. De kan köras lokalt (på samma dator som värden) eller på distans (på externa plattformar), och ansvarar för att hantera klientbegäranden och tillhandahålla strukturerade svar. Servrar exponerar specifika funktioner via det standardiserade Model Context Protocol.

**Servrar** är tjänster som tillhandahåller kontext och funktioner. De:

- **Registrering av funktioner**: Registrerar och exponerar tillgängliga primitiver (resurser, promptar, verktyg) för klienter
- **Hantering av begäranden**: Tar emot och kör verktygsanrop, resursbegäranden och promptbegäranden från klienter
- **Tillhandahållande av kontext**: Tillhandahåller kontextuell information och data för att förbättra modellens svar
- **Tillståndshantering**: Bibehåller programmets tillstånd med explicita handtag som skickas
  i begäranden vid behov; MCP `2026-07-28` har inga sessioner på protokollnivå
- **Aviseringar i realtid**: Skickar ändringsaviseringar endast till klienter som har anmält sig via `subscriptions/listen`; förloppsinformation om begäranden stannar i svarströmmen för den ursprungliga begäran

Vem som helst kan utveckla servrar för att utöka modellernas funktioner med specialiserad funktionalitet, och de stöder både lokal och fjärrbaserad distribution.

### 4. Serverprimitiver

Servrar i Model Context Protocol (MCP) tillhandahåller tre centrala **primitiver** som definierar de grundläggande byggstenarna för avancerad interaktion mellan klienter, värdar och språkmodeller. Dessa primitiver anger vilka typer av kontextuell information och åtgärder som är tillgängliga via protokollet.

MCP-servrar kan exponera valfri kombination av följande tre centrala primitiver:

#### Resurser

**Resurser** är datakällor som tillhandahåller kontextuell information till AI-program. De representerar statiskt eller dynamiskt innehåll som kan förbättra modellens förståelse och beslutsfattande:

- **Kontextuella data**: Strukturerad information och kontext för användning av AI-modeller
- **Kunskapsbaser**: Dokumentarkiv, artiklar, handböcker och forskningsrapporter
- **Lokala datakällor**: Filer, databaser och lokal systeminformation  
- **Externa data**: API-svar, webbtjänster och data från fjärrsystem
- **Dynamiskt innehåll**: Realtidsdata som uppdateras utifrån externa förhållanden

Resurser identifieras med URI:er och kan upptäckas med `resources/list` och hämtas med `resources/read` metoder:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Dessa URI:er är exempel på identifierare, inte begäranden om åtkomst till systemen.
Parametriserade resurser annonseras via `resources/templates/list`.
Värden väljer vilket resursinnehåll som ska ingå i modellens kontext.

#### Promptar

**Promptar** är återanvändbara mallar som hjälper till att strukturera interaktioner med språkmodeller. De tillhandahåller standardiserade interaktionsmönster och mallbaserade arbetsflöden:

- **Mallbaserade interaktioner**: Förstrukturerade meddelanden och inledningar till konversationer
- **Arbetsflödesmallar**: Standardiserade sekvenser för vanliga uppgifter och interaktioner
- **Exempel med få exempel**: Exempelbaserade mallar för modellinstruktioner
- **Instruktioner som värden väljer**: Mallar som värden kan inkludera i modellens kontext, inte ett sätt för en server att åsidosätta värdens systeminstruktioner
- **Dynamiska mallar**: Parametriserade promptar som anpassas till specifika kontexter

Promptar stöder variabelsubstitution och kan upptäckas via `prompts/list` och hämtas med `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Detta är exempeltext för en mall, inte ett MCP-meddelande på nätverksnivå eller en obligatorisk
interpoleringssyntax. Servern implementerar argumentsubstitution; användaren
väljer vanligtvis en prompt via värden.

#### Verktyg

**Verktyg** är körbara funktioner som en modell kan föreslå att använda. Värden tillämpar policy- och samtyckeskontroller, varefter dess MCP-klient skickar anropet till servern. Verktyg representerar MCP-ekosystemets ”verb”:

- **Körbara funktioner**: Avgränsade åtgärder som modeller kan anropa med specifika parametrar
- **Integration med externa system**: API-anrop, databasfrågor, filåtgärder, beräkningar
- **Unik identitet**: Varje verktyg har ett eget namn, en beskrivning och ett parameterschema
- **Strukturerad I/O**: Verktyg godtar validerade parametrar och returnerar strukturerade svar med angivna typer
- **Åtgärdsfunktioner**: Gör det möjligt för modeller att utföra verkliga åtgärder och hämta aktuella data

Verktyg definieras med JSON Schema för parameterverifiering och upptäcks via `tools/list` och körs via `tools/call`. Verktyg kan också innehålla **ikoner** som ytterligare metadata för bättre presentation i användargränssnittet.

**Verktygsannoteringar**: Verktyg stöder beteendeannoteringar (t.ex. `readOnlyHint`, `destructiveHint`) som beskriver det avsedda beteendet. Dessa är obetrodda ledtrådar, inte behörighetsbeviljanden eller bevis på säkerhet.

Den här konceptuella verktygsdefinitionen är protokolldata, inte ett registreringsanrop för ett SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Servern validerar argument och tillämpar standardvärden för utelämnade argument i sin
implementation; en JSON Schema- `default` annotering fyller inte i några värden.
När du anpassar MCP-verktyg för en modellleverantör ska du bevara hela
`inputSchema`, inklusive `$defs`, referenser och sammansättningsnyckelord. Återskapa den inte
utifrån enbart `properties` och `required`. Om leverantören inte
stöder en schem funktion ska du rapportera begränsningen i stället för att tyst ta bort
begränsningar. Behåll validering på serversidan även när värden också validerar.
Se de slutliga [reglerna för verktygsscheman](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Klientprimitiver

I Model Context Protocol (MCP), **kan klienter** exponera primitiver som gör det möjligt för servrar att begära ytterligare funktioner från värdprogrammet. Dessa klientprimitiver möjliggör rikare och mer interaktiva serverimplementationer som kan komma åt AI-modellernas funktioner och användarinteraktioner.

### Sampling

> **Utfasad i MCP `2026-07-28`:** Sampling är fortfarande tillgängligt för
> kompatibilitet, men nya implementationer bör integrera direkt med ett API från en LLM-
> leverantör. Funktionen kan tas bort i den första specifikationsrevisionen som
> släpps den 28 juli 2027 eller senare. Se
> [Vad har ändrats i MCP: Specifikationen 2026-07-28](./mcp-2026-07-28.md).

**Sampling** gör det möjligt för servrar att begära språkmodellsvar från klientens AI-program. Den här primitiven gör det möjligt för servrar att använda LLM-funktioner utan att bädda in egna modellberoenden:

- **Modelloberoende åtkomst**: Servrar kan begära svar utan att inkludera LLM-SDK:er eller hantera modellåtkomst
- **AI inom ramen för en begäran**: En server kan begära ett svar medan den hanterar en klientbegäran som stöds, med förbehåll för värdens policy
- **Rekursiva LLM-interaktioner**: Stöder komplexa scenarier där servrar behöver AI-hjälp vid bearbetning
- **Dynamisk innehållsgenerering**: Gör det möjligt för servrar att skapa kontextuella svar med hjälp av värdens modell
- **Stöd för verktygsanrop**: Servrar kan inkludera `tools` och `toolChoice` parametrar som gör att klientens modell kan anropa verktyg under sampling

I den här revisionen bäddar sampling för kompatibilitet in `sampling/createMessage` i
ett `InputRequiredResult`; det är inte ett fristående RPC-anrop från server till klient.

### Roots

> **Utfasad i MCP `2026-07-28`:** Roots är fortfarande tillgängligt för
> kompatibilitet, men nya implementationer bör skicka kataloger eller filer via
> verktygsparametrar, resurs-URI:er eller serverkonfiguration. Rötter kan tas bort
> i den första specifikationsrevisionen som släpps den 28 juli 2027 eller senare. Se
> avsnittet
> [Nyheter i MCP: specifikationen 2026-07-28](./mcp-2026-07-28.md).

**Rötter** ger klienter ett standardiserat sätt att identifiera filsystemets
platser som är relevanta för servrar:

- **Filsystemshänvisningar**: Identifierar kataloger och filer som är relevanta för begäran
- **Separat auktorisering**: Ger inte åtkomst och upprätthåller ingen säkerhetsgräns
- **Förfrågningsbaserad funktion**: Klienter anger stöd för Roots i metadata för begäran
- **URI-baserad identifiering**: Roots använder `file://` URI:er för att identifiera åtkomliga kataloger och filer

I MCP `2026-07-28`begär en server `roots/list` medan en klientbegäran som stöds behandlas, via en
`InputRequiredResult` när den behandlar en klientbegäran som stöds. Klienten
returnerar rötterna när den försöker igen med den ursprungliga begäran.

### Framkallande av information

**Framkallande av information** gör det möjligt för servrar att begära ytterligare information eller bekräftelse från användare via klientgränssnittet:

- **Begäran om användarinmatning**: Servrar kan vid behov be om ytterligare information för att verktyg ska kunna köras
- **Bekräftelsedialoger**: Begär användarens godkännande för känsliga åtgärder eller åtgärder med stor påverkan
- **Interaktiva arbetsflöden**: Gör det möjligt för servrar att skapa stegvisa interaktioner med användare
- **Dynamisk insamling av parametrar**: Samla in saknade eller valfria parametrar medan ett verktyg körs

Framkallande av information använder metoden `elicitation/create` i ett
`InputRequiredResult` för att samla in användarinmatning via klientens gränssnitt.
Värden måste ange den relevanta förmågan att framkalla information. Den kan avböja
eller avbryta, och servern får inte förutsätta att ett nytt försök görs. Formulärbaserat framkallande
får inte användas för att samla in lösenord, token eller andra känsliga autentiseringsuppgifter.

**Framkallande av information i URL-läge**: Servrar kan begära en interaktion på webben utanför bandet.
Värden visar destinationen så att användaren kan granska den; när interaktionen slutförs
innebär det inte i sig att en orelaterad verktygsåtgärd är auktoriserad. I den här
revisionen får klienten reda på resultatet genom att försöka igen med den ursprungliga begäran, inte
via `notifications/elicitation/complete`.

### Loggning

> **Föråldrat i MCP `2026-07-28`:** Loggning är fortfarande tillgänglig för
> kompatibilitet, men nya implementationer bör använda `stderr` med stdio och
> OpenTelemetry för strukturerad observerbarhet. Loggning kan tas bort
> i den första specifikationsrevisionen som släpps den 28 juli 2027 eller senare. Se
> [Nyheter i MCP: specifikationen 2026-07-28](./mcp-2026-07-28.md).

**Loggning** gör det möjligt för servrar att skicka strukturerade loggmeddelanden till klienter för felsökning, övervakning och operativ insyn:

- **Stöd för felsökning**: Gör det möjligt för servrar att tillhandahålla detaljerade körningsloggar för felsökning
- **Operativ övervakning**: Skicka statusuppdateringar och prestandamått till klienter
- **Felrapportering**: Tillhandahåll detaljerad felkontext och diagnostisk information
- **Granskningsspår**: Skapa omfattande loggar över serveråtgärder och beslut

Kompatibel loggning kräver `io.modelcontextprotocol/logLevel` i den
ursprungliga begärans `_meta`; utan den får servern inte skicka
`notifications/message`. `logging/setLevel` har tagits bort. Skriv aldrig diagnostiska
loggar till stdout för en stdio-server, som är reserverad för protokollmeddelanden.

## Informationsflödet i MCP

Model Context Protocol (MCP) definierar ett strukturerat informationsflöde mellan värdar, klienter, servrar och modeller. Genom att förstå flödet blir det tydligare hur användarförfrågningar behandlas och hur externa verktyg och data integreras i modellsvar.

- **Värden skapar en klient**
  Värden skapar en protokollklient för en server med stdio eller Streamable HTTP, de två standardtransportmekanismerna. Anpassade transportmekanismer kräver en uttrycklig överenskommelse; WebSocket är inte en standardtransport för MCP.

- **Upptäckt av version och funktioner**
  Klienten kan anropa `server/discover` för att ta reda på vilka versioner och funktioner servern stöder. Varje begäran innehåller sin version och klientfunktioner i `_meta`; ingen initieringshandshake skapar en session.

- **Användarförfrågan**  
  Användaren interagerar med värden (till exempel genom att ange en prompt eller ett kommando). Värden samordnar modellkonversationen; MCP-klienten ersätter inte värden och anropar inte modellen åt den.

- **Användning av resurser eller verktyg**  
  - Klienten kan begära ytterligare kontext eller resurser från servern (till exempel filer, databasposter eller artiklar i en kunskapsbas) för att berika modellens förståelse.
  - Om modellen föreslår ett verktyg (till exempel för att hämta data eller utföra en beräkning), kontrollerar värden behörigheter och eventuella godkännanden som krävs innan klienten skickar namnet och argumenten till servern.

- **Serverkörning**  
  Servern tar emot resurs- eller verktygsbegäran, utför de nödvändiga åtgärderna (till exempel genom att köra en funktion, fråga en databas eller hämta en fil)och returnerar resultaten till klienten i ett strukturerat format.

- **Generering av svar**  
  Klienten returnerar protokollresultatet till värden. Värden behandlar serverinnehåll som obetrodda data och avgör vad som ska tas med i modellinteraktionen.

- **Presentation av resultat**  
  Värden visar modellens svar och relevanta verktygs- eller resursresultat för användaren. MCP standardiserar inte API:et för modellleverantörer eller värdens användargränssnitt.

Det här flödet gör det möjligt för MCP att stödja avancerade, interaktiva och kontextmedvetna AI-applikationer genom att sömlöst koppla modeller till externa verktyg och datakällor.

## Protokollarkitektur och lager

MCP består av två separata arkitekturlager som samverkar för att tillhandahålla ett komplett kommunikationsramverk:

### Datalager

Det **datalagret** implementerar MCP:s kärnprotokoll med **JSON-RPC 2.0** som grund. Lagret definierar meddelandestrukturen, semantiken och interaktionsmönstren:

#### Kärnkomponenter

- **JSON-RPC 2.0-protokoll**: All kommunikation använder ett standardiserat JSON-RPC 2.0-meddelandeformat för metodanrop, svar och aviseringar
- **Versionshantering och upptäckt**: Anger protokollversion och klientfunktioner per begäran; `server/discover` anger vilka funktioner servern stöder
- **Serverprimitiver**: Gör det möjligt för servrar att tillhandahålla kärnfunktioner via verktyg, resurser och prompter
- **Klientindata**: Använder MRTR för att begära indata från användaren (begära ytterligare indata); Sampling och Roots är fortfarande föråldrade kompatibilitetsfunktioner
- **Aviseringar**: Skiljer prenumerationer på ändringar som användaren valt att få från förfrågningsrelaterade förlopp

#### Viktiga funktioner

- **Förhandling av protokollversion**: Använder datum-baserad versionshantering (YYYY-MM-DD) för att säkerställa kompatibilitet
- **Upptäckt av funktioner**: Klienter kan upptäcka serverfunktioner och ange sina egna i varje begäran
- **Uttryckligt applikationstillstånd**: Tillstånd anges via vanliga argument, till exempel ett serverutfärdat korg-ID, inte via dolda protokollsessioner; ett ID ersätter aldrig auktorisering

### Transportlager

Transportlagret **hanterar kommunikationskanaler, meddelandeinramning och autentisering mellan MCP-deltagare:** hanterar kommunikationskanaler, meddelandeinramning och autentisering mellan MCP-deltagare:

#### Transportmekanismer som stöds

1. **STDIO-transport**:
   - Använder radavgränsad JSON-RPC via standardindata/och standardutdata för direkt kommunikation mellan processer
   - Lämplig för lokala processer på samma dator utan en HTTP-lyssnare
   - Används ofta för lokala MCP-serverimplementationer

2. **Streamable HTTP-transport**:
   - Använder HTTP POST för meddelanden från klient till server  
   - Returnerar antingen JSON eller begärandeavgränsade Server-Sent Events (SSE) som svar, en ström av händelser via HTTP; HTTP-klienter måste ha stöd för båda
   - Möjliggör kommunikation med fjärrservrar över nätverk
   - Använder MCP:s OAuth-auktoriseringsspecifikation för skyddade fjärrservrar
   - Har ingen fristående GET-händelseström; ändringar som användaren valt att ta emot använder en POST `subscriptions/listen` svarsström

#### Transportabstraktion

Transportlagret abstraherar kommunikationsdetaljer från datalagret, vilket gör att samma JSON-RPC 2.0-meddelandeformat kan användas med alla transportmekanismer. Den här abstraktionen gör det enkelt för applikationer att växla mellan lokala servrar och fjärrservrar.

### Säkerhetsaspekter

MCP-implementationer måste följa flera viktiga säkerhetsprinciper för att säkerställa säkra, tillförlitliga och tryggade interaktioner i alla protokolloperationer:

- **Användarens samtycke och kontroll**: Användare måste uttryckligen samtycka innan data hämtas eller åtgärder utförs. De bör ha tydlig kontroll över vilka data som delas och vilka åtgärder som godkänns, med stöd av intuitiva användargränssnitt för granskning och godkännande av aktiviteter.

- **Datasekretess**: Användardata bör endast exponeras med uttryckligt samtycke och måste skyddas med lämpliga åtkomstkontroller. MCP-implementationer måste skydda mot obehörig dataöverföring och säkerställa att sekretessen upprätthålls genom alla interaktioner.

- **Verktygssäkerhet**: Gör tillgängliga verktyg och deras anrop synliga, låt användarna neka dem och bekräfta känsliga åtgärder eller åtgärder med stora konsekvenser. MCP kräver inte en separat bekräftelsedialog för varje anrop. Auktorisering på serversidan krävs även om en värd har godkänt anropet.

Det här är implementeringsansvar, inte garantier som automatiskt följer av att
MCP används. För HTTP ska `Origin`valideras, lokala utvecklingslyssnare bindas till
loopback och skyddade begäranden autentiseras. Se
[säkerhetskraven för transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Kodexempel: centrala komponenter

Dessa kompletta stdio-servrar exponerar ett `add` verktyg. Aritmetiken gör exemplet
deterministiskt: ingen väder-API, inga autentiseringsuppgifter och inget konto hos en modellleverantör behövs.
Varje SDK hanterar inramning, upptäckt, metadata per begäran och resultatomslag.
Använd en klient som är konfigurerad för MCP `2026-07-28`, inte en klient som endast stöder `initialize`-protokollet.
Det här är referensimplementationer, inte förutsättningar för den konceptuella
övningen. Följ den guidade konfigurationen genom att köra
[den första serverlektionen](../03-GettingStarted/01-first-server/README.md) i stället;
den innehåller miljön och arbetsflödet för testning.

### .NET: attribut och beroendeinjektion

Med .NET SDK 10 skapar du ett konsolprojekt och lägger till de låsta paketen:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Ersätt `Program.cs` med:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Bygg med `dotnet build`. Konfigurera MCP-klienten så att den startar `dotnet` med
den kompilerade `ConceptsServer.dll` sökvägen som argument. Använd den kompilerade DLL-filen
i stället för `dotnet run` så att byggutdata inte kan förvanska stdout.
Attribut beskriver verktyget; .NET:s generiska värd registrerar det och ansvarar för
avstängning av serverprocessen. Den här värdabstraktionen i .NET är inte AI-värden
som beskrevs tidigare i lektionen.
Den uttryckliga protokollversionen avvisar äldre initiering.

Källor: [Snabbstart för# C SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
och [alternativ för protokollversion](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderna serverfunktioner

Java-SDK:t delar upp det moderna protokollet i
`io.modelcontextprotocol.modern`. En verktygsfunktion tillhandahåller både en liståtgärd
och en namnuppslagning; transporten hanterar protokollet utan någon initierings-
handshake.

Med JDK 25 och Maven skapar du en tom projektkatalog och placerar den här
`pom.xml` i den:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Skapa katalogerna `src/main/java` i projektet och spara sedan detta som
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Bygg klassen och kopiera dess körningsberoenden:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Konfigurera klienten så att den startar `java` med argumenten `-cp`,
`target/classes;target/dependency/*`och `AddServer`med projektets
katalog som arbetskatalog. På Linux och macOS använder du `:` i stället för
`;` som klassökiljare. Funktionen validerar argumenten innan
hanteraren körs. Håll processen igång med `start().block()` tills stdin stängs.

För ett Java-projekt baserat på ett ramverk och bygganvisningar använder du
[Java-lösningen för den första servern](../03-GettingStarted/01-first-server/solution/java/README.md).
Källor: [modern stdio-serverfixtur](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
och [validerad verktygsfunktion](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: typhintar och dekoratorer

Använd Python 3.13.17 och det officiella `mcp` paketet, inte det separata
tredjepartspaketet `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Kör installationskommandot med en aktuell version av pip som stöder `--python`, eller
aktivera `.venv` och kör `python -m pip install "mcp==2.3.0"`.
Spara detta som `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Konfigurera klienten så att den startar den virtuella miljöns Python-tolk
med den absoluta sökvägen `server.py` . Typhintar skapar argumentschemat;
dekoratorn registrerar funktionen. Den här servern stöder moderna begäranden;
SDK:t stöder även äldre klienter, så konfigurera klienten uttryckligen för
`2026-07-28` när du testar den här lektionen.

Källa: [minimal server för Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
och [serverimplementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: scheman och en serverfabrik

Använd Node.js 26.14.0. Installera det modulära server-
paketet och Zod i en tom katalog:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Spara detta som `server.mjs` (tillägget `.mjs` aktiverar ES-moduler):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Konfigurera klienten så att den startar `node` med den absoluta sökvägen `server.mjs` .
`registerTool` kopplar ett validerat schema till dess implementation.
`serveStdio` väljer modernt serverbeteende; att ansluta en server direkt till
`StdioServerTransport` är den äldre metoden i det här SDK:t, även om en version är
konfigurerad. `legacy: "reject"` förhindrar oavsiktlig reservväg.

Källor: [registreringsexempel för TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
och [modern stdio-ingångspunkt](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Prova samma åtgärd på olika språk

Om du redan har konfigurerat en modern klient skickar du `server/discover`, sedan `tools/list`, och anropar `add`
med `{"a": 2, "b": 3}`. Resultatet bör motsvara `5`. SDK:erna kan omsluta ett
primitivt resultat på olika sätt, så granska `content` och, om det finns,
`structuredContent` i stället för att anta att alla SDK:er returnerar identisk text.
Skicka också ett icke-numeriskt argument och kontrollera att det misslyckas i stället för att ge en
lyckad summa. Granska vilka versioner som stöds vid upptäckt och de faktiska metadata för
begäran: en process som körs bevisar inte i sig vilket protokoll den hanterar.

Alla fyra inbäddade servrar använder stdio och väntar på klientindata; om du kör en i
en vanlig terminal skrivs inget chatsvar ut. Reservera stdout enbart
för MCP-meddelanden och använd stderr för diagnostik. Om klienten inte kan starta
servern kontrollerar du den körbara filen och den absoluta sökvägen till skriptet eller DLL-filen, dess arbetskatalog
och den installerade SDK-versionen. Om upptäckten misslyckas kontrollerar du att
klienten använder `2026-07-28` i stället för den äldre initialiseringshandskakningen.
Granska serverns stderr i stället för att anta att en process som körs
svarar. För en guidad klient, se
[klientlektionen](../03-GettingStarted/02-client/README.md).

## Säkerhet och auktorisering

MCP innehåller flera inbyggda begrepp och mekanismer för att hantera säkerhet och auktorisering i hela protokollet:

1. **Kontroll av verktygsbehörigheter**:  
  Klienter kan ange vilka verktyg en modell får använda för varje begäran eller arbetsflöde.
  Detta minskar oavsiktlig exponering för modellen, men är inte åtkomstkontroll
  på serversidan. Servern måste självständigt auktorisera anroparen för varje begäran.

2. **Autentisering**:  
  Skyddade fjärrservrar följer MCP:s OAuth-auktoriseringsspecifikation.
  Validera bearer-token för den avsedda resursen och skilj mellan
  autentisering (vem som anropar) och auktorisering (vad de får göra).

3. **Validering**:  
  Varje verktyg definierar förväntade typer och begränsningar, och servern måste validera
  argumenten före körning. Schemasvalidering i sig förhindrar inte injektioner:
  använd parametriserade databasfrågor, säkra API:er för underprocesser och uttryckliga sökvägsgränser
  i implementationen.

4. **Hastighetsbegränsning**:  
  För att förebygga missbruk och säkerställa rättvis användning av serverresurser kan MCP-servrar
  införa hastighetsbegränsningar för verktygsanrop och åtkomst till resurser. Begränsningarna kan
  tillämpas per användare, autentiseringsuppgift, åtgärd eller globalt.

Genom att kombinera dessa mekanismer ger MCP en säker grund för att integrera språkmodeller med externa verktyg och datakällor, samtidigt som användare och utvecklare får finkornig kontroll över åtkomst och användning.

## Protokollmeddelanden och kommunikationsflöde

MCP-kommunikation använder strukturerade **JSON-RPC 2.0** meddelanden för att möjliggöra tydliga och tillförlitliga interaktioner mellan värdar, klienter och servrar. Protokollet definierar särskilda meddelandemönster för olika typer av åtgärder:

### Grundläggande meddelandetyper

#### Metadata för begäran och upptäckt

- **Metadata per begäran**: Varje `2026-07-28` begäran är fristående.
  Protokollversion och klientfunktioner i `_meta` krävs. Klientens
  identitet (`clientInfo`) är en SHOULD: exemplen i kursen skickar den som en
  konvention och godtar begäranden utan den. Alla tre är självdeklarerade
  påståenden från klienten, inte autentisering; auktorisera aldrig en begäran baserat på
  dem. Steget `identity-is-optional` i
  [trådliga avskriften i 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  testar detta.
- **`server/discover` Begäran**: Hämtar protokollversioner som stöds, serverns
  identitet, funktioner och tillägg när klienten behöver dem.
- **Streamable HTTP-rubriker**: HTTP-begäranden innehåller `MCP-Protocol-Version` och
  `Mcp-Method`; `tools/call`, `resources/read`, och `prompts/get` innehåller även
  `Mcp-Name`, i enlighet med meddelandekroppens `name` eller resursens `uri`. Protokollrubriken
  måste överensstämma med versionsmetadata i meddelandekroppen.

De `initialize`/`notifications/initialized` handshake- och protokollbaserade sessions-ID:n hör till
tidigare protokollrevisioner och ingår inte i MCP `2026-07-28`.

#### Upptäcktsmeddelanden

- **`tools/list` Begäran**: Hittar tillgängliga verktyg på servern
- **`resources/list` Begäran**: Visar tillgängliga resurser (datakällor)
- **`prompts/list` Begäran**: Hämtar tillgängliga promptmallar

#### Körningsmeddelanden

- **`tools/call` Begäran**: Kör ett specifikt verktyg med angivna parametrar
- **`resources/read` Begäran**: Hämtar innehåll från en specifik resurs
- **`prompts/get` Begäran**: Hämtar en promptmall med valfria parametrar

#### Indataförfrågningar på klientsidan

- **`elicitation/create`**: Servern begär användarindata via klientens
  gränssnitt medan en klientbegäran behandlas.
- **`sampling/createMessage`**: Inaktuell serverbegäran om komplettering från en LLM.
- **`roots/list`**: Inaktuell serverbegäran om klientens filsystemsrötter.

Med `2026-07-28`, använder indatabegäranden från server till klient mönstret med
`InputRequiredResult` flera tur-och-retur-utbyten i stället för att förlita sig på en beständig session.

#### Aviseringsmeddelanden

Ändringsaviseringar kräver en begäran som stöds för `subscriptions/listen` med
motsvarande opt-in-filter och en bekräftelse. De sänds inte ut
till varje ansluten klient:

- **`notifications/tools/list_changed`**: Servern meddelar klienten om verktygsändringar
- **`notifications/resources/list_changed`**: Servern meddelar klienten om resursändringar  
- **`notifications/prompts/list_changed`**: Servern meddelar klienten om promptändringar

Begärandeomfattad `notifications/progress` kräver en förloppstoken från
klienten och förblir kopplad till den ursprungliga begäran, inte till
strömmen för ändringsprenumerationer. Slutförda cachelagringsbara resultat från upptäckt, listning och
resursläsning kräver `ttlMs` och `cacheScope`; använd den annonserade
giltighetstiden och separera privata cacheminnen efter auktoriseringskontext, inte enbart efter
användare. Cachelagra inte interimresultat från MRTR eller resultat från omförsök med
`inputResponses` eller `requestState`. Se
[prenumerationer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
och [cachelagring](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Meddelandestruktur

Alla MCP-meddelanden följer JSON-RPC 2.0-formatet och innehåller:

- **Begärandemeddelanden**: Innehåller `id` och `method`; moderna MCP-begäranden kräver även `params._meta`, trots att JSON-RPC-grundstandarden gör `params` valfritt
- **Svarmeddelanden**: Innehåller `id` och antingen `result` eller `error`  
- **Aviseringsmeddelanden**: Innehåller `method` och valfri `params` (ingen `id` eller förväntat svar)

Objekt med lyckade resultat kräver också `resultType`: `"complete"` för ett slutgiltigt
resultat eller `"input_required"` för ett interimresultat från MRTR. Om
`resultType` saknas ska det behandlas som `"complete"` endast från en server med en äldre protokollrevision
; en server daterad 2026-07-28 MÅSTE skicka det. En klient MÅSTE betrakta ett
`resultType` värde som den inte känner igen som ogiltigt. Protokollfel
använder ett JSON-RPC- `error`; ett misslyckat verktygsanrop kan i stället vara ett slutfört
verktygsresultat med `isError: true`. Betrakta ingetdera som ett lyckat resultat.

Den här strukturerade kommunikationen säkerställer tillförlitliga, spårbara och utbyggbara interaktioner och stöder avancerade scenarier som realtidsuppdateringar, kedjade verktygsanrop och robust felhantering.

### Tillägget Tasks

I MCP `2026-07-28`är Tasks ett officiellt tillägg, inte en experimentell
kärnfunktion. Det använder en omarbetad `tasks/get`, `tasks/update`, och
`tasks/cancel` livscykel; `tasks/list` togs bort. Det experimentella
`2025-11-25` Tasks-API:t är inte bakåtkompatibelt med det här tillägget. Se
[Vad som har ändrats i MCP: specifikationen från 2026-07-28](./mcp-2026-07-28.md).

**Tasks** tillhandahåller beständiga exekveringsomslag för senare hämtning av resultat och
statusspårning:

- **Långvariga åtgärder**: Spåra beräkningsintensiva beräkningar, arbetsflödesautomatisering och batchbearbetning
- **Uppskjutna resultat**: Kontrollera uppgiftsstatus och hämta resultat när åtgärderna är slutförda
- **Statusspårning**: Övervaka uppgiftens förlopp genom definierade livscykeltillstånd
- **Åtgärder i flera steg**: Stöd komplexa arbetsflöden som sträcker sig över flera interaktioner

Tasks omsluter vanliga MCP-begäranden för att möjliggöra asynkrona körningsmönster för åtgärder som inte kan slutföras omedelbart.

## Viktigaste punkterna

- **Arkitektur**: MCP använder en klient-server-arkitektur där värdar hanterar flera klientanslutningar till servrar
- **Deltagare**: Ekosystemet omfattar värdar (AI-program), klienter (protokollanslutningar)och servrar (funktionsleverantörer)
- **Transportmekanismer**: Kommunikationen stöder stdio (lokalt) och Streamable
  HTTP (fjärranslutet); `2026-07-28` tar bort den fristående GET-händelseströmmen
- **Grundläggande primitiver**: Servrar exponerar verktyg (körbara funktioner), resurser (datakällor)och promptar (mallar)
- **Klientprimitiver**: Elicitation stöder användarindata, medan Sampling och
  Roots endast finns kvar som inaktuella kompatibilitetsfunktioner
- **Tillägg**: Det officiella Tasks-tillägget tillhandahåller beständig exekvering
  med omslag för långvariga åtgärder
- **Protokollgrund**: Bygger på JSON-RPC 2.0 med datum- och versionsangivelser
  (aktuellt: `2026-07-28`)
- **Realtidsfunktioner**: Stöder opt-in-ändringsprenumerationer och begärandeomfattade förloppsaviseringar
- **Säkerhet i första hand**: Uttryckligt användarsamtycke, skydd av dataintegritet och säker transport är grundläggande krav

## Övning

Öva utan att installera något:

1. En användare ber en assistent att addera 2 och 3. Identifiera värden, klient, server,
   verktyg, indata och resultat i det här scenariot.
2. Nämn en åtgärd som värden bör vidta innan ett verktygsanrop med betydande konsekvenser.
3. Utforma ett verktyg som är användbart inom ditt område. Skriv dess namn, indataparametrar,
   förväntade utdata och en situation där en modell kan föreslå det.

**Kontrollera ditt arbete:** Assistentprogrammet är värden, dess MCP-komponent
är klienten och kalkylatorprogrammet är servern. Dess `add` verktyg
tar emot `2` och `3` och returnerar `5`. Värden bör visa åtgärden och be om
bekräftelse när den är känslig eller får betydande konsekvenser; servern måste
fortfarande auktorisera begäran. Svaret för ditt eget verktyg kan variera.

---

## Nästa steg

Fortsätt till [revisionen från 2026-07-28](./mcp-2026-07-28.md) för att förstå
den aktuella begärandemodellen och känna igen äldre exempel. Bygg sedan en
[första server](../03-GettingStarted/01-first-server/README.md).
[säkerhetslektionen](../02-Security/README.md) följer efter den inledande praktiska
sekvensen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->