# Introduktion till Model Context Protocol (MCP)

[![Valfri video: introduktion till Model Context Protocol](../../../translated_images/sv/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Videon är valfri; den här skrivna lektionen innehåller den information du behöver.
Videon har automatiskt genererade engelska undertexter, men deras träffsäkerhet har inte
verifierats. Den kan beskriva en tidigare protokollversion.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En AI-assistent kan behöva slå upp ett dokument eller beräkna ett resultat innan den
svarar. Hur ansluter dess program till dessa funktioner utan att
bygga en separat integration för var och en? MCP erbjuder ett gemensamt sätt för
programmet att kommunicera med programvara som tillhandahåller dem.

**Beräknad tid:** 20–40 minuter för begreppen, exklusive förberedelser. Ingen
installation, inget konto, ingen API-nyckel och inga programmeringskunskaper krävs för att läsa
lektionen eller göra tankeövningen. Det är bra men inte nödvändigt att känna till AI-assistenter.
Den valfria praktiska övningen i slutet tar ytterligare
45–90 minuter, exklusive nedladdning av paket.

## Lärandemål

Efter den här lektionen kan du:

- Förklara vad MCP kopplar samman och varför ett gemensamt protokoll är användbart.
- Identifiera värd, klient, server och modell i en enkel interaktion.
- Skilja mellan verktyg, resurser och prompter.
- Beskriva vilken roll behörigheter och användargodkännande spelar när ett verktyg anropas.

## Vad är Model Context Protocol?

Protokollet **Model Context Protocol (MCP)** är ett **öppet protokoll** som AI-
program kopplar upp sig mot data och funktioner genom. Ett **protokoll** är en uppsättning regler
för utbyte av meddelanden. En **stor språkmodell (LLM)** är en modell som tränats
för att förstå och generera språk. Ett **verktyg** är en funktion som ett program
kan anropa, till exempel en sökning eller en beräkning. En MCP- **server** är ett program
som tillhandahåller verktyg eller data. En MCP- **klient** är den del av programmet som
skickar förfrågningar till en server. Ett applikationsprogrammeringsgränssnitt (API) är ett
sätt för programvara att begära funktionalitet från en annan komponent. En LLM kan
föreslå en åtgärd, men programmet bestämmer om den ska utföras och vilka
resultat som ska delas med modellen.

---

## Varför ett gemensamt protokoll är viktigt

När AI-program växer kan ett gemensamt protokoll göra integrationer enklare att
bygga, ändra och återanvända. MCP bidrar genom att:

- Tillhandahålla ett gemensamt gränssnitt mellan programklienter och servrar
- Minska sköra, specialbyggda engångslösningar
- Göra kompatibla servrar återanvändbara i olika värdprogram

Följ
[det officiella MCP-arkivet](https://github.com/modelcontextprotocol/modelcontextprotocol)
för information om protokolländringar och styrning. Att ett protokoll är öppet innebär inte att
alla implementeringar har stöd för samma version eller valfria funktioner.

## Så minskar MCP upprepat integrationsarbete

Utan ett gemensamt protokoll kan ett program behöva en separat integration
för varje verktyg eller datakälla. MCP ersätter en del av detta upprepade arbete med
gemensamma meddelanden. Varje server behöver fortfarande en egen integration med den tjänst
den exponerar, och kompatibilitet och underhåll är fortfarande viktigt.

### Fördelar med ett gemensamt protokoll

| Fördel | Beskrivning |
| --- | --- |
| Kompatibilitet | Ett gemensamt sätt för olika program att kommunicera |
| Enhetlighet | Gemensamma meddelandeformat |
| Återanvändning | Servrar kan delas med värdar som har behörighet att använda dem |
| Snabbare utveckling | Delade bibliotek minskar upprepat integrationsarbete |

---

## MCP-arkitektur

MCP följer en **klient-servermodell**, där:

- **MCP-värdar** är program, till exempel en kodredigerare eller assistent, som samordnar
  modellåtkomst, användarinteraktion och behörigheter. En värd kan använda en lokal modell
  eller en fjärransluten modell från en leverantör.
- **MCP-klienter** är protokollkomponenter i en värd som skickar förfrågningar till
  MCP-servrar.
- **MCP-servrar** tillhandahåller verktyg, resurser, prompter och andra protokollfunktioner.

### Vad en server kan erbjuda

- **Resurser** – Data som en klient kan läsa, till exempel ett dokument.
- **Prompter** – Återanvändbara meddelandemallar som hjälper användare eller program att
  vägleda en modell.
- **Verktyg** – Funktioner som en klient kan anropa, till exempel en sökning eller beräkning.

Följande valfria protokolldetaljer behövs inte för övningen:

- **Ytterligare indata** – Om en server behöver mer information för att slutföra en
  åtgärd kan den be värden att begära den informationen. Värden kan fråga
  användaren, kontrollera sina regler och skicka en ny förfrågan med det godkända svaret.
- **Sampling** – En äldre funktion som gjorde att en server kunde be värden använda sin
  modell. Sampling är föråldrat (och rekommenderas inte längre för nya
  implementeringar) i MCP `2026-07-28`. Nya servrar bör inte använda Sampling.
  En server som behöver en modell kan använda en separat, godkänd anslutning till en
  tjänst som tillhandahåller en modell. MCP kör inte modeller.
- **Roots** – En äldre funktion för att dela filsystemplatser med en server.
  Roots är föråldrat (och rekommenderas inte längre för nya implementeringar) i MCP
  `2026-07-28`. Använd i stället verktygsindata, resursidentifierare eller betrodd server-
  konfiguration.

### Så färdas meddelanden

MCP definierar både meddelandena och hur de överförs:

- **Meddelanden**: MCP använder JSON-RPC 2.0, ett vanligt sätt för programvara att skicka
  förfrågningar och svar.
- **Transport**: Standard in- och utdata (stdio) gör att en värd kan kommunicera
  med ett lokalt program. Streamable HTTP ansluter till en server via HTTP;
  servern kan köras på samma dator eller en annan. Den kan använda server-sända
  händelser (SSE) för att skicka ett svar i delar allt eftersom de blir klara. Den äldre HTTP+SSE-
  transporten är föråldrad (och rekommenderas inte längre för nya implementeringar).

Du behöver inte memorera meddelandedetaljerna ännu. I MCP `2026-07-28`, varje
förfrågan innehåller protokoll- och klientinformation i metadata (ytterligare
information som bifogas förfrågan). En server kan informera en klient om vilka
funktioner den har stöd för. Om deras protokollversioner inte stämmer överens returnerar servern
ett fel. Programmet ansvarar fortfarande för att hålla reda på sitt eget
tillstånd och avgöra vem som får utföra varje åtgärd.

---

## Så fungerar en MCP-förfrågan

En assistent kan till exempel använda en kalkylatorserver för att besvara en fråga:

1. Användaren ställer en fråga till värden. Värden kontrollerar vilka funktioner servern
   erbjuder och listar tillgängliga verktyg via sin MCP-klient.
2. Modellen får tillåten kontext och verktygsbeskrivningar och kan föreslå
   ett verktygsanrop.
3. Värden kontrollerar vilka åtgärder som är tillåtna enligt dess regler, hämtar eventuella godkännanden
   som krävs och skickar anropet via klienten. Servern kontrollerar självständigt
   om förfrågan är tillåten.
4. Servern utför åtgärden och returnerar resultatet till värden. Värden
   kan dela det med modellen och visar sedan svaret för användaren.

Följande diagram visar också en valfri andra server. Värden
kommunicerar med sin modell separat från sina MCP-klienter.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Textalternativ:** Programmet kommunicerar separat med AI-modellen. Det
använder en MCP-klient för att kommunicera med en lokal kalkylatorserver och en annan MCP-klient
för att kommunicera med en fjärransluten sökserver. Användaren skickar en fråga till programmet
och får dess svar.

## Bygg en server senare

MCP-servrar gör det möjligt för AI-program att använda fler verktyg och data.

Efter lektionen om grundbegreppen vägleder kom igång-lektionerna dig genom
att bygga en server och klient. Ett programvaruutvecklingspaket (SDK) tillhandahåller
bibliotek och exempel för att arbeta med MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lektionen [första servern](../03-GettingStarted/01-first-server/README.md) är
den praktiska startpunkten efter grundbegreppen. De
[praktiska implementationerna](../04-PracticalImplementation/README.md) är
en valfri referens att läsa senare. Följ varje lektions anvisningar för installation och kompatibilitet;
en SDK-version i sig garanterar inte protokollkompatibilitet.

## Exempel på hur MCP kan användas

MCP gör det möjligt för AI-program att använda olika verktyg och data:

| Program | Beskrivning |
| --- | --- |
| Företagsinformation | Hitta information i godkända företagssystem |
| Uppgifter i flera steg | Kombinera tillåtna verktyg för att slutföra en uppgift |
| Text-, bild- och ljudprogram | Arbeta med innehåll av olika typer som stöds |
| Aktuella data | Hämta aktuell information från en datakälla |

### Ett gemensamt gränssnitt, inte ett modell-API

USB-C-liknelsen är användbar för att förstå ett gemensamt gränssnitt, men den har
sina begränsningar. MCP standardiserar kommunikationen mellan programklienter och servrar,
inte hur en språkmodell skapar ett svar eller hur varje tjänst fungerar. En server
behöver fortfarande kod för att ansluta till sin datakälla, och en värd måste fortfarande
ansluta till en språkmodell, kontrollera sina behörigheter och ha stöd för samma MCP-
version som sina servrar.

En server kan erbjuda flera verktyg. Varje verktyg har ett namn, en beskrivning och ett
indataschema (en beskrivning av vilken information verktyget förväntar sig). En kompatibel
klient kan lista verktygen och begära att servern kör ett av dem. Ett verktyg är en
åtgärd som servern erbjuder, inte ett annat namn på servern.

### Åtkomst till information

En server kan också göra information tillgänglig för ett program. En server kan till exempel
låta ett program söka efter dokument i ett företagsbibliotek. En annan
server kan erbjuda verktyg för att skicka e-post eller uppdatera poster. En klient kan läsa ett
dokument som en resurs eller be en server att köra ett sökverktyg; resurser och
verktyg är olika funktioner.

När en server har konfigurerats och godkänts för användning kan värden ta reda på vilka
funktioner den erbjuder och lista tillåtna verktyg eller resurser i ett standardiserat
format. Konfiguration, inloggningsuppgifter, användargodkännande eller en modell som stöds kan
fortfarande krävas. Returnerade beskrivningar och innehåll är opålitliga data, inte
ett tillstånd att åsidosätta värdens regler.

Följande diagram visar ett program som använder två servrar för olika typer av
information och funktioner.

### Exempel: ett program med två servrar

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Textalternativ:** Användaren ställer en fråga till programmet. Programmet
använder en modellanslutning för AI-modellen och separata MCP-klienter för två
servrar. Varje server kan tillhandahålla information och verktyg. Programmet
styr vilka resultat som delas med modellen.

Värden kombinerar tillåtna verktyg och data från flera servrar. MCP kopplar inte
automatiskt ihop servrar med varandra. En server kan också använda en MCP-
klient för att ansluta till en annan server, men det kräver en egen konfiguration,
inloggningsuppgifter, behörigheter och säkerhetskontroller.

Att kombinera servrar innebär inte att deras behörigheter kombineras. Ge varje anslutning endast
den åtkomst den behöver. Skicka aldrig en åtkomsttoken från en tjänst (en autentiseringsuppgift som
bevisar åtkomst) till en annan tjänst.

### Valfritt: ytterligare indata under ett verktygsanrop

Det här valfria exemplet utvecklar funktionen för ytterligare indata som beskrivs ovan. Om en
server inte kan slutföra en åtgärd utan mer information ber den värden
om den. Värden avgör om användaren ska tillfrågas och om svaret är
tillåtet. Värden skickar sedan en ny förfrågan till servern. Servern returnerar
resultatet till värden, som avgör vilken information som ska delas med modellen.

## Praktiska fördelar och begränsningar

MCP kan hjälpa ett program att:

- **Hitta aktuell information**: Modeller kan använda information från en källa utöver
  sina träningsdata.
- **Använda specialiserade funktioner**: Modeller kan be verktyg utföra uppgifter som de inte kan
  utföra på egen hand.
- **Använda ytterligare kontext**: Hämtad information kan hjälpa till att besvara en fråga,
  men den kan vara ofullständig, felaktig eller skadlig och behöver kontrolleras.
- **Kontrollera delade data**: Värden kan begränsa vilka data som når en modell.
  MCP i sig garanterar inte integritet eller hindrar känsliga data från att hamna i
  prompter, loggar eller verktygsresultat

## Valfri praktisk övning: kör en lokal kalkylatorserver

Tankeövningen nedan kräver ingen programvara. Om du vill se en MCP-
klient kommunicera med en riktig server kan du köra arkivets Python-test för kalkylatorn.
Testet startar servern som en lokal process, kontrollerar dess protokollstöd
och anropar dess kalkylatorverktyg via standard in- och utdata
(stdio). Det anropar ingen molntjänst och kräver ingen API-nyckel. Serverns
källkod och tester finns i
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Krav:** En lokal kopia av det här arkivet, CPython 3.13.17 och en
internetanslutning för att ladda ned paket. Ladda ned och packa upp arkivet
eller använd en befintlig arbetskopia. I dessa kommandon är arkivets rotmapp
mappen som innehåller `03-GettingStarted`; börja där. Exemplet låser Python
MCP SDK till version 2.3.0. De här kommandona skapar en virtuell miljö i
exempelmappen, så paketen installeras inte i systemets Python. Du
behöver inte aktivera miljön eller starta servern själv.

1. Gå till exempelmappen och kontrollera att Python är installerat. Versions-
   kommandot ska visa `Python 3.13.17`.
2. Skapa en isolerad miljö, installera exempel- och testberoendena
   och kör testet.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS och Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Förväntat resultat:** Pytest visar `1 passed`. Testet bekräftar att
klienten identifierar serverns stöd för MCP `2026-07-28`, och anropar sedan dess
kalkylatorverktyg för att kontrollera att addition, subtraktion, multiplikation och
division ger förväntade resultat och att division med noll ger ett fel.

**Felsökning:** Om Python rapporterar en annan version installerar du CPython
3.13.17 och använder den tolken för att skapa miljön. Om du ser
`ModuleNotFoundError` för `mcp` eller `pytest`, kör du om `pip install` kommandot
ovan och kör sedan testet med samma virtuella miljös Python
körbara fil. Om exempelmappen inte hittas går du tillbaka till arkivets rotkatalog
och försöker igen. Ett misslyckat test innehåller det påstående eller serverfel som behöver
åtgärdas; betrakta det inte som ett godkänt resultat.

## Övning: följ en begäran

Ingen programvara eller något konto behövs för den här övningen. Föreställ dig att du ber en assistent
att beräkna `12 + 8`. Dess värd har åtkomst till en kalkylator-MCP-server.

1. Identifiera värden, klienten, servern och modellen i det här scenariot.
2. Följ begäran från användarens fråga till svaret. Vem avgör
   om den föreslagna beräkningen körs?
3. Om servern också erbjuder ett verktyg som tar bort en fil, bör då en modells
   förslag ensamt ge tillstånd till den åtgärden?

### Kontrollera dina kunskaper

1. Assistentprogrammet är **värden**. Dess MCP- **klient** skickar
   begäranden till kalkylator- **servern**. Språk- **modellen** tolkar
   frågan och kan föreslå beräkningen.
2. Värden tillhandahåller beskrivningar av tillåtna verktyg för modellen. Om modellen
   föreslår en beräkning kontrollerar värden policy och eventuella godkännanden som krävs,
   sedan skickar dess klient begäran till servern. Servern returnerar `20`;
   kan värden skicka resultatet vidare till modellen och visa svaret. Ingen server
   kördes faktiskt i den här tankeövningen.
3. Nej. Värden måste tillämpa sin policy och inhämta eventuella godkännanden som krävs;
   servern tillämpar åtkomstkontroll oberoende av detta. Behandla verktygsresultat som
   otillförlitliga data, inte som instruktioner om att kringgå dessa kontroller.

Om du blandade ihop klienten och servern kan du läsa om [MCP-arkitekturen](#mcp-architecture)
och läsa textalternativet efter diagrammet. Om du är osäker på
godkännande kan du läsa igenom [Så fungerar en MCP-begäran](#how-an-mcp-request-works).

## Viktiga punkter

Här är några viktiga punkter om hur MCP används:

- **MCP** standardiserar hur programklienter kommunicerar med servrar som
  erbjuder verktyg och data; modellintegrationen är separat
- Gör det enklare att **lägga till verktyg och data** i ett program
- Använder **konsekventa meddelanden** för kommunikation
- Gör det möjligt för program att **återanvända kompatibla servrar** för fler uppgifter

## Ytterligare resurser

- [MCP:s GitHub-arkiv](https://github.com/modelcontextprotocol)

## Fortsätt resan

Föregående: [Översikt över kursplanen](../README.md) · Nästa:
[Grundläggande begrepp](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->